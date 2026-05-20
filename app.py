import random
from flask import Flask,render_template,redirect,url_for,session,flash
from forms import entryform,gameform

app=Flask(__name__)

app.config["SECRET_KEY"]='4731a00de3e108827d1ca43f00c468863ecc9f84'


@app.route("/",methods=["POST","GET"])
def home():
    form=entryform()
    if form.validate_on_submit():
        return(redirect(url_for("game")))
    return render_template("entryform.html",form=form)




@app.route("/game",methods=["POST","GET"])
def game():
        words=["manideep","manoj","jarvis","hello"]
        if "word" not in session:
            session["word"]=random.choice(words).lower()
            session["chances"]=5
        if "jumble" not in session:    
            session["jumble"]="".join(random.sample(session["word"],len(session["word"])))        
        form=gameform()
        if form.validate_on_submit():
            guess=form.guess.data
            if guess==session["word"]:
                flash("YOUWON")
                return redirect(url_for("gameover"))
            else:
                 session['chances']-=1
                 if session["chances"]<=0:
                    flash("gameover") 
                    flash("youloose")    
                    return(redirect(url_for('gameover')))  
            
        return render_template("game.html",form=form,jumble=session["jumble"],chances=session["chances"],word=session["word"])

@app.route("/gameover")
def gameover():
     return render_template("gameover.html")    

if __name__=="__main__":
     app.run(debug=True)