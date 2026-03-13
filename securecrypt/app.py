from flask import Flask, render_template, request
from encryption.text_encrypt import encrypt_text
from encryption.text_decrypt import decrypt_text
from security.key_generator import generate_key

app = Flask(__name__)

# Load or generate encryption key
key = generate_key()


# Function to detect encrypted text
def is_encrypted(text):
    return text.startswith("gAAAA")


@app.route("/", methods=["GET", "POST"])
def index():

    result = ""
    input_text = ""

    if request.method == "POST":

        input_text = request.form.get("text", "")
        action = request.form.get("action")

        if input_text.strip() == "":
            result = "⚠️ Please enter text"
            return render_template("index.html", result=result)

        try:

            if action == "encrypt":
                result = encrypt_text(input_text, key)

            elif action == "decrypt":
                result = decrypt_text(input_text, key)

            elif action == "auto":

                if is_encrypted(input_text):
                    result = decrypt_text(input_text, key)
                else:
                    result = encrypt_text(input_text, key)

        except Exception as e:
            result = f"❌ Error: {str(e)}"

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)