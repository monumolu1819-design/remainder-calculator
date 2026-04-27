from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>Fun Remainder Calculator</title>
    <style>
        body {
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #8e44ad, #f39c12);
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }

        .container {
            background: white;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0px 10px 30px rgba(0,0,0,0.25);
            text-align: center;
            width: 360px;
            animation: fadeIn 0.6s ease;
        }

        @keyframes fadeIn {
            from {opacity: 0; transform: translateY(20px);}
            to {opacity: 1; transform: translateY(0);}
        }

        h1 {
            margin-bottom: 5px;
            color: #333;
        }

        .creator {
            font-size: 14px;
            color: #777;
            margin-bottom: 20px;
        }

        p {
            font-size: 15px;
            color: #555;
        }

        input {
            width: 90%;
            padding: 12px;
            margin: 10px 0;
            border-radius: 10px;
            border: 1px solid #ccc;
            font-size: 15px;
            transition: 0.3s;
        }

        input:focus {
            border-color: #f39c12;
            outline: none;
            box-shadow: 0 0 6px #f39c12;
        }

        button {
            background: #f39c12;
            color: white;
            border: none;
            padding: 10px 15px;
            margin: 5px;
            border-radius: 10px;
            font-size: 15px;
            cursor: pointer;
            transition: 0.3s;
        }

        button:hover {
            background: #e67e22;
            transform: scale(1.05);
        }

        .reset {
            background: #8e44ad;
        }

        .reset:hover {
            background: #732d91;
        }

        .result {
            margin-top: 20px;
            padding: 12px;
            border-radius: 10px;
            font-weight: bold;
        }

        .even {
            background: #d4edda;
            color: #155724;
        }

        .odd {
            background: #f8d7da;
            color: #721c24;
        }

        .error {
            background: #fff3cd;
            color: #856404;
        }

        .footer {
            margin-top: 15px;
            font-size: 12px;
            color: #aaa;
        }
    </style>
</head>
<body>

<div class="container">
    <h1>🎉 Remainder Fun Zone</h1>
    <div class="creator">Made by Mrityunjay Dubey 🚀</div>

    <p>Enter two numbers and let’s see if the remainder is EVEN or ODD 😎</p>

    <form method="post">
        <input type="number" name="num1" placeholder="Enter first number" required>
        <input type="number" name="num2" placeholder="Enter second number" required>
        <br>
        <button type="submit">✨ Check Now</button>
        <button type="reset" class="reset">🔄 Reset</button>
    </form>

    {% if result %}
        <div class="result {{ status }}">
            {{ result }}
        </div>
    {% endif %}

    <div class="footer">Have fun with math! 🎯</div>
</div>

</body>
</html>
'''

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    status = ""

    if request.method == "POST":
        try:
            num1 = int(request.form["num1"])
            num2 = int(request.form["num2"])

            if num2 == 0:
                result = "⚠️ Oops! You can't divide by zero!"
                status = "error"
            else:
                remainder = num1 % num2

                if remainder % 2 == 0:
                    result = f"🎯 Remainder is {remainder} → EVEN 🎉"
                    status = "even"
                else:
                    result = f"🔥 Remainder is {remainder} → ODD 😄"
                    status = "odd"

        except:
            result = "⚠️ Something went wrong! Try valid numbers."
            status = "error"

    return render_template_string(HTML, result=result, status=status)

if __name__ == "__main__":
    app.run