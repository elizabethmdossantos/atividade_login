from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "super_chave_secreta"

# Simulando um usuario salvo no banco
usuario_db = {
    "email": "admin@email.com",
    "senha": generate_password_hash("123456")
}

@app.route("/")
def home():
    if "usuario" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        senha = request.form["senha"]

        if email == usuario_db["email"] and check_password_hash(usuario_db["senha"], senha):
            session["usuario"] = email
            return redirect(url_for("dashboard"))
        else:
            return "Email ou senha invalidos"
        
    return render_template("login.html")
    
@app.route("/dashboard")
def dashboard():
    if "usuario" not in session:
        return redirect(url_for("login"))
    return render_template("dashboard.html")

@app.route("/logout")
def logout():
    session.pop("usuario", None)
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True , port=8000)