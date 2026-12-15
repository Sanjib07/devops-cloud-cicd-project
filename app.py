
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>DevOps Cloud Dashboard</title>

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: 'Segoe UI', Arial, sans-serif;
                background: #f4f7fb;
                color: #1e293b;
            }

            header {
                background: #ffffff;
                padding: 22px 8%;
                display: flex;
                justify-content: space-between;
                align-items: center;
                border-bottom: 1px solid #e5eaf1;
            }

            .logo {
                font-size: 21px;
                font-weight: 700;
                color: #2563eb;
            }

            .live {
                background: #dcfce7;
                color: #15803d;
                padding: 8px 15px;
                border-radius: 20px;
                font-size: 13px;
                font-weight: 600;
            }

            .container {
                max-width: 1100px;
                margin: 55px auto;
                padding: 0 22px;
            }

            .welcome {
                background: linear-gradient(120deg, #1e40af, #2563eb);
                color: white;
                padding: 45px;
                border-radius: 18px;
                margin-bottom: 30px;
            }

            .welcome h1 {
                font-size: 34px;
                margin-bottom: 12px;
            }

            .welcome p {
                color: #dbeafe;
                line-height: 1.7;
            }

            .section-title {
                margin: 30px 0 17px;
                font-size: 21px;
            }

            .cards {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
                gap: 18px;
            }

            .card {
                background: white;
                padding: 24px;
                border-radius: 14px;
                border: 1px solid #e5eaf1;
                box-shadow: 0 4px 15px rgba(15, 23, 42, 0.04);
            }

            .card .icon {
                font-size: 27px;
                margin-bottom: 15px;
            }

            .card h3 {
                font-size: 16px;
                margin-bottom: 9px;
            }

            .card p {
                color: #64748b;
                font-size: 14px;
                line-height: 1.6;
            }

            .status {
                color: #15803d !important;
                font-weight: 700;
            }

            .tech {
                display: flex;
                flex-wrap: wrap;
                gap: 12px;
                margin-top: 15px;
            }

            .tech span {
                background: #eaf1ff;
                color: #1d4ed8;
                padding: 10px 16px;
                border-radius: 8px;
                font-size: 14px;
                font-weight: 600;
            }

            .footer {
                text-align: center;
                color: #64748b;
                padding: 35px 10px;
                font-size: 13px;
            }

            @media (max-width: 600px) {
                .welcome {
                    padding: 28px;
                }

                .welcome h1 {
                    font-size: 26px;
                }

                header {
                    padding: 18px 5%;
                }
            }
        </style>
    </head>

    <body>

        <header>
            <div class="logo">☁ DevOps Cloud</div>
            <div class="live">● Application Running</div>
        </header>

        <main class="container">

            <section class="welcome">
                <h1>Hi Sanjib 👋</h1>
                <h2>Welcome to DevOps!</h2>
                <p>
                    This is my first cloud-ready application.
                    Explore my automated CI/CD deployment dashboard.
                </p>
            </section>

            <h2 class="section-title">Application Overview</h2>

            <section class="cards">

                <div class="card">
                    <div class="icon">🚀</div>
                    <h3>Application Status</h3>
                    <p class="status">● Running Successfully</p>
                    <p>Flask application is active.</p>
                </div>

                <div class="card">
                    <div class="icon">🐳</div>
                    <h3>Containerization</h3>
                    <p>Docker</p>
                    <p>Application packaged in a container.</p>
                </div>

                <div class="card">
                    <div class="icon">⚙️</div>
                    <h3>CI/CD Pipeline</h3>
                    <p>Jenkins</p>
                    <p>Automated build and testing workflow.</p>
                </div>

                <div class="card">
                    <div class="icon">☁️</div>
                    <h3>Cloud Infrastructure</h3>
                    <p>AWS + Terraform</p>
                    <p>Cloud provisioning planned.</p>
                </div>

            </section>

            <h2 class="section-title">Technology Stack</h2>

            <div class="tech">
                <span>Python</span>
                <span>Flask</span>
                <span>Jenkins</span>
                <span>Docker</span>
                <span>GitHub</span>
                <span>Ansible</span>
                <span>Terraform</span>
                <span>AWS (Planned)</span>
            </div>

        </main>

        <footer class="footer">
            DevOps Cloud CI/CD Project | Developed by Sanjib Kumar Barick
            <br><br>
            Built with Python, Flask and Docker
        </footer>

    </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({
        "application": "DevOps Cloud Demo",
        "status": "Healthy"
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
