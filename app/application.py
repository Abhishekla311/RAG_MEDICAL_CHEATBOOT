from flask import Flask, render_template, request, session, redirect, url_for
from app.components.retriever import create_qa_chain
from dotenv import load_dotenv
import os
from markupsafe import Markup

load_dotenv()
HF_TOKEN = os.environ.get("HF_TOKEN")

app = Flask(__name__)
app.secret_key = os.urandom(24)

# 💡 FIX: Load the chain ONCE at startup instead of inside the route
try:
    qa_chain = create_qa_chain()
except Exception as startup_err:
    print(f"⚠️ Critical initialization error: {startup_err}")
    qa_chain = None

def nl2br(value):
    return Markup(value.replace("\n" , "<br>\n"))
app.jinja_env.filters['nl2br'] = nl2br

@app.route("/" , methods=["GET","POST"])
def index():
    if "messages" not in session:
        session["messages"] = []
        
    if request.method == "POST":
        user_input = request.form.get("prompt")
        if user_input:
            messages = session["messages"]
            messages.append({"role" : "user" , "content": user_input})
            session["messages"] = messages
            
            # 💡 Fail safely if the chain failed to load at server startup
            if qa_chain is None:
                return render_template("index.html", messages=session["messages"], error="Error: QA Chain was not initialized properly on startup.")
                
            try:
                # 💡 Removed 'qa_chain = create_qa_chain()' from here to speed it up!
                response = qa_chain.invoke({"query" : user_input})
                result = response.get("result" , "No response")
                
                messages.append({"role" : "assistant" , "content" : result})
                session["messages"] = messages
            except Exception as e:
                error_msg = f"Error : {str(e)}"
                return render_template("index.html" , messages = session["messages"] , error = error_msg)
                
        return redirect(url_for("index"))
        
    return render_template("index.html" , messages=session.get("messages" , []))

@app.route("/clear")
def clear():
    session.pop("messages" , None)
    return redirect(url_for("index"))

if __name__ == "__main__":
    # 💡 Hint: Set debug=True if you want the app to auto-restart when code changes
    app.run(host="0.0.0.0" , port=5000 , debug=False , use_reloader = False)
