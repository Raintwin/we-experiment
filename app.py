from flask import Flask, render_template, request

app = Flask(__name__)

# This route handles both when you visit the page and when you submit the form
@app.route("/", methods=["GET", "POST"])
def home():
    user_name = None
    if request.method == "POST":
        # Catch the data typed into the HTML form
        raw_user = request.form.get("username", "")
        user_name = raw_name.strip() or none
        
        # You could run any Python logic here! (Like your calculator math)
        print(f"Python received this name from the browser: {user_name}")

    # Send the HTML file back to the browser, optionally passing data to it
    return render_template("index.html", name=user_name)

if __name__ == "__main__":
    app.run(debug=True)
    
