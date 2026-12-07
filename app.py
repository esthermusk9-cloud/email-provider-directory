from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html>
<head>
<title>Email Provider Directory</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body {
    margin: 0;
    min-height: 100vh;
    font-family: Arial, sans-serif;
    background: linear-gradient(135deg, #172b3a, #596b79);
    display: flex;
    justify-content: center;
    align-items: center;
}
.panel {
    width: 90%;
    max-width: 600px;
    padding: 30px 20px;
    text-align: center;
    color: white;
    box-sizing: border-box;
}
.logo {
    font-size: 75px;
    margin-bottom: 20px;
}
h1 {
    font-size: 28px;
    margin-bottom: 35px;
}
a {
    display: block;
    padding: 20px 10px;
    margin: 15px 0;
    border-radius: 12px;
    text-decoration: none;
    font-size: 21px;
    font-weight: bold;
    color: white;
}
.gmail { background: #d93025; }
.outlook { background: #1769e0; }
.aol { background: #5146df; }
.office { background: #e85b12; }
.yahoo { background: #7020bd; }
.other { background: #2454c6; }
.notice {
    margin-top: 25px;
    font-size: 13px;
    line-height: 1.5;
}
</style>
</head>
<body>
<div class="panel">
    <div class="logo">✉</div>
    <h1>Select Your E-Mail Provider</h1>

    <a class="gmail" href="https://accounts.google.com/"
       target="_blank" rel="noopener">Sign in with Gmail</a>

    <a class="outlook" href="https://outlook.live.com/"
       target="_blank" rel="noopener">Sign in with Outlook</a>

    <a class="aol" href="https://login.aol.com/"
       target="_blank" rel="noopener">Sign in with AOL</a>

    <a class="office" href="https://www.microsoft365.com/"
       target="_blank" rel="noopener">Sign in with Office 365</a>

    <a class="yahoo" href="https://login.yahoo.com/"
       target="_blank" rel="noopener">Sign in with Yahoo</a>

    <a class="other" href="https://www.google.com/search?q=email+providers"
       target="_blank" rel="noopener">Other Mail Providers</a>

    <p class="notice">
      Independent email-provider directory.
      Sign-in takes place on each provider's official website.
    </p>
</div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

if __name__ == "__main__":
    app.run(debug=False)