from flask import Flask, render_template_string

app = Flask(__name__)

html_page = """
<!DOCTYPE html>
<html>
<head>
    <title>Mountain Ambience</title>
    <style>
        html, body {
            margin: 0;
            padding: 0;
            height: 100%;
            font-family: 'Segoe UI', sans-serif;
            color: #fff;
            background: url('https://wallpapercave.com/wp/wp4511457.jpg') no-repeat center center fixed;
            background-size: cover;
        }
        .content {
            background-color: rgba(0, 0, 0, 0.6);
            padding: 40px;
            max-width: 300px;
            margin-left: 40px;
            margin-top: 40px;
            border-radius: 10px;
        }
        h1 { font-size: 28px; text-shadow: 1px 1px 2px #000; }
        p, label { font-size: 18px; }
        button, select, input[type="text"] {
            padding: 10px;
            font-size: 16px;
            margin: 10px 0;
            width: 100%;
        }
        #greeting, #dropdownResult, #optionResult {
            margin-top: 20px;
            font-weight: bold;
        }
        audio {
            display: none;
        }
    </style>
</head>
<body>
    <!-- Ambient music autoplay -->
    <audio autoplay loop>
        <source src="https://cdn.pixabay.com/download/audio/2022/03/15/audio_7b6c3c9b3d.mp3?filename=mountain-path-ambient-110624.mp3" type="audio/mpeg">
        Your browser does not support the audio element.
    </audio>

    <div class="content">
        <h1>Welcome to the Mountains</h1>

        <form onsubmit="greetUser(event)">
            <input type="text" id="nameInput" placeholder="Enter your name" required>
            <button type="submit">Greet Me</button>
        </form>
        <p id="greeting"></p>

        <label for="infoSelect">Select an Attribute:</label>
        <select id="infoSelect" onchange="showSelection()">
            <option value="">--Select--</option>
            <option value="Location">Location</option>
            <option value="Gender">Gender</option>
            <option value="Hair Color">Hair Color</option>
            <option value="Height">Height</option>
            <option value="Weight">Weight</option>
        </select>
        <p id="dropdownResult"></p>

        <label for="optionSelect">Choose a Hair Color:</label>
        <select id="optionSelect" onchange="showOptionSelection()">
            <option value="">--Select--</option>
            <option value="Brunette">Brunette</option>
            <option value="Blonde">Blonde</option>
            <option value="Redhead">Redhead</option>
            <option value="Sandy Blonde">Sandy Blonde</option>
            <option value="Grey Hair">Grey Hair</option>
        </select>
        <p id="optionResult"></p>
    </div>

    <script>
        function greetUser(event) {
            event.preventDefault();
            const name = document.getElementById('nameInput').value;
            document.getElementById('greeting').textContent = `Hello, ${name}! 👋`;
        }

        function showSelection() {
            const selected = document.getElementById('infoSelect').value;
            document.getElementById('dropdownResult').textContent = selected ? `You selected: ${selected}` : '';
        }

        function showOptionSelection() {
            const selected = document.getElementById('optionSelect').value;
            document.getElementById('optionResult').textContent = selected ? `You picked: ${selected}` : '';
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(html_page)

if __name__ == '__main__':
    app.run(debug=True)

