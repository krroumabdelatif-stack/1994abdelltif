from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Calcul Section Câble NF C15-100 | ElectricHome</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            color: #fff; min-height: 100vh; padding: 20px;
        }
        .container { max-width: 500px; margin: 0 auto; }
        header { text-align: center; margin-bottom: 30px; }
        header h1 { font-size: 28px; margin-bottom: 5px; }
        header p { opacity: 0.8; font-size: 14px; }
        .calc-box {
            background: rgba(255,255,255,0.1);
            padding: 25px; border-radius: 15px;
            backdrop-filter: blur(10px);
        }
        label { display: block; margin: 15px 0 5px; font-weight: 600; font-size: 14px; }
        input {
            width: 100%; padding: 12px; border-radius: 8px;
            border: 2px solid rgba(255,255,255,0.2);
            background: rgba(0,0,0,0.2); color: #fff; font-size: 16px;
        }
        input::placeholder { color: rgba(255,255,255,0.5); }
        button {
            width: 100%; margin-top: 20px; padding: 15px;
            background: #ff6b35; color: #fff; border: none;
            border-radius: 8px; font-size: 16px; font-weight: bold;
            cursor: pointer; transition: 0.3s;
        }
        button:hover { background: #ff5722; transform: translateY(-2px); }
        .resultat {
            margin-top: 25px; padding: 20px;
            background: rgba(76, 175, 80, 0.2);
            border-radius: 15px; border: 2px solid #4CAF50;
        }
        .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 15px; margin: 15px 0; }
        .highlight { 
            grid-column: 1/3; background: rgba(255,255,255,0.15); 
            padding: 12px; border-radius: 8px; font-size: 18px;
        }
        .pro-box {
            margin-top: 20px; padding: 15px;
            background: rgba(255, 193, 7, 0.2);
            border: 2px solid #ffc107; border-radius: 10px;
        }
        .pro-box h3 { margin-bottom: 8px; }
        .pro-box p { font-size: 13px; line-height: 1.6; margin-bottom: 10px; }
        .pro-btn { background: #ffc107; color: #000; padding: 10px; margin-top: 5px; }
        footer { text-align: center; margin-top: 30px; font-size: 12px; opacity: 0.6; }
        small { display: block; margin-top: 10px; opacity: 0.7; }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>⚡ Calcul Section de Câble</h1>
            <p>Conforme NF C15-100 • 100% Gratuit pour les pros • Par ElectricHome</p>
        </header>

        <form method="POST" class="calc-box">
            <label>Puissance de l'appareil (W)</label>
            <input type="number" name="puissance" placeholder="Ex: 2000 pour radiateur" required>
            
            <label>Longueur du câble aller-retour (m)</label>
            <input type="number" name="longueur" placeholder="Ex: 25" step="0.1" required>
            
            <button type="submit">CALCULER MAINTENANT</button>
        </form>

        {% if resultat %}
        <div class="resultat">
            <h2>📋 Résultat pour ElectricHome</h2>
            <div class="grid">
                <div><strong>Courant:</strong> {{ resultat.courant }} A</div>
                <div><strong>Section calculée:</strong> {{ resultat.section_calc }} mm²</div>
                <div class="highlight"><strong>Section NF C15-100:</strong> {{ resultat.section_finale }} mm²</div>
                <div><strong>Disjoncteur conseillé:</strong> {{ resultat.disjoncteur }}</div>
            </div>
            <small>* Chute de tension 3% max selon norme NF C15-100</small>
            
            <div class="pro-box">
                <h3>🔥 Version PRO 4.99€/mois - Bientôt</h3>
                <p>✓ Export PDF pour client<br>✓ Sauvegarde historique<br>✓ 0 publicité</p>
                <button class="pro-btn">Réserver mon accès Pro</button>
            </div>
        </div>
        {% endif %}

        <footer>
            <p>Outil créé par ElectricHome pour la communauté des électriciens FR/CH/BE/CA</p>
        </footer>
    </div>
</body>
</html>
"""

SECTIONS_STD = [1.5, 2.5, 4, 6, 10, 16, 25, 35]

def calcul_section(puissance, longueur, tension=230, chute=3):
    courant = puissance / tension
    section = (0.017 * 2 * longueur * courant) / ((chute/100) * tension)
    section_finale = next(s for s in SECTIONS_STD if s >= section)
    disjoncteur = '16A' if section_finale <= 2.5 else '20A' if section_finale <= 4 else '32A'
    return {
        'courant': round(courant, 2),
        'section_calc': round(section, 2),
        'section_finale': section_finale,
        'disjoncteur': disjoncteur
    }

@app.route('/', methods=['GET', 'POST'])
def index():
    resultat = None
    if request.method == 'POST':
        puissance = float(request.form['puissance'])
        longueur = float(request.form['longueur'])
        resultat = calcul_section(puissance, longueur)
    return render_template_string(HTML_TEMPLATE, resultat=resultat)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
