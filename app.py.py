from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<h1>何言ってもちゃんと聞かないBot</h1>

{% if not name %}
    <form method="POST">
        <p>あなたの名前はなに？</p>
        <input name="name" required>
        <button type="submit">決定</button>
    </form>
{% else %}
    <p>{{ name }}さんこんにちは！</p>

    <form method="POST">
        <input type="hidden" name="name" value="{{ name }}">
        <input name="message" placeholder="メッセージを入力" required>
        <button type="submit">送信</button>
    </form>

    {% if reply %}
        <p>{{ reply }}</p>
    {% endif %}
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def home():
    name = ""
    reply = ""

    if request.method == "POST":
        name = request.form.get("name", "")
        message = request.form.get("message", "")

        if message:
            reply = f'{name}さんこんにちは(><)「{message}」なんですね！ほかに用はありますか？'
        elif message:
            reply = f'{name}さんこんにちは(><)「{message}」なんですね！ほかに用はありますか？'

    return render_template_string(HTML, name=name, reply=reply)

if __name__ == "__main__":
    app.run(debug=True)