from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mi Producto | Landing Page</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        body {
            background-color: #f8fafc;
            color: #1e293b;
            line-height: 1.6;
        }
        header {
            background: #ffffff;
            padding: 1.2rem 5%;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
            position: sticky;
            top: 0;
            z-index: 100;
        }
        .logo {
            font-size: 1.5rem;
            font-weight: 800;
            color: #2563eb;
            text-decoration: none;
        }
        nav a {
            margin-left: 1.5rem;
            text-decoration: none;
            color: #475569;
            font-weight: 500;
            transition: color 0.3s;
        }
        nav a:hover {
            color: #2563eb;
        }
        .hero {
            text-align: center;
            padding: 6rem 5%;
            background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
            color: #ffffff;
        }
        .hero h1 {
            font-size: 3rem;
            margin-bottom: 1rem;
            max-width: 800px;
            margin-left: auto;
            margin-right: auto;
        }
        .hero p {
            font-size: 1.2rem;
            margin-bottom: 2rem;
            max-width: 600px;
            margin-left: auto;
            margin-right: auto;
            opacity: 0.9;
        }
        .btn {
            display: inline-block;
            background: #ffffff;
            color: #2563eb;
            padding: 0.9rem 2rem;
            border-radius: 8px;
            text-decoration: none;
            font-weight: 700;
            font-size: 1rem;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(0, 0, 0, 0.15);
        }
        .features {
            padding: 5rem 5%;
            max-width: 1100px;
            margin: 0 auto;
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 2rem;
        }
        .card {
            background: #ffffff;
            padding: 2rem;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.04);
            text-align: center;
        }
        .card h3 {
            margin-bottom: 0.8rem;
            color: #0f172a;
        }
        .card p {
            color: #64748b;
            font-size: 0.95rem;
        }
        .cta {
            background: #0f172a;
            color: #ffffff;
            text-align: center;
            padding: 4rem 5%;
        }
        .cta h2 {
            font-size: 2rem;
            margin-bottom: 1rem;
        }
        .cta p {
            margin-bottom: 2rem;
            color: #94a3b8;
        }
        footer {
            text-align: center;
            padding: 2rem;
            background: #020617;
            color: #64748b;
            font-size: 0.9rem;
        }
    </style>
</head>
<body>
    <header>
        <a href="#" class="logo">NovaApp</a>
        <nav>
            <a href="#caracteristicas">Características</a>
            <a href="#empezar">Empezar</a>
        </nav>
    </header>

    <section class="hero">
        <h1>Impulsa tus ideas al siguiente nivel</h1>
        <p>La plataforma todo en uno diseñada para simplificar tu flujo de trabajo y multiplicar tus resultados desde el primer día.</p>
        <a href="#empezar" class="btn">Comenzar Gratis</a>
    </section>

    <section id="caracteristicas" class="features">
        <div class="card">
            <h3>Rápido y Ligero</h3>
            <p>Optimizado para ofrecer el máximo rendimiento sin configuraciones complicadas.</p>
        </div>
        <div class="card">
            <h3>Diseño Responsivo</h3>
            <p>Adaptado perfectamente a dispositivos móviles, tablets y computadoras de escritorio.</p>
        </div>
        <div class="card">
            <h3>Fácil de Escalar</h3>
            <p>Construido sobre Python y Flask, listo para crecer junto con tu proyecto.</p>
        </div>
    </section>

    <section id="empezar" class="cta">
        <h2>¿Listo para probarlo?</h2>
        <p>Despliega tu aplicación en cuestión de segundos.</p>
        <a href="#" class="btn">Crear Cuenta</a>
    </section>

    <footer>
        &copy; 2026 NovaApp. Todos los derechos reservados.
    </footer>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)