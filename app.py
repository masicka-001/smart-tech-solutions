# KOVA MOBILES SOLUTION - 0701788919 - ALIBABA STYLE + ORDER + SAMSUNG A08 ADDED
from flask import Flask, render_template_string, request, redirect, url_for, session, send_from_directory
import urllib.parse, csv, os

app = Flask(__name__)
app.secret_key = "kova-mobiles-solution-phones-123"
WHATSAPP = "254701788919"
WA_MSG = "Hi Kova Mobiles Solution! Hope you are doing well! I saw a phone on your website and I would love to order it. Please help me with details. Thank you so much!"

@app.route('/<filename>')
def serve_root_image(filename):
    if filename.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')):
        static_path = os.path.join(os.path.dirname(__file__), "static", "images", filename)
        if os.path.exists(static_path):
            return send_from_directory(os.path.join(os.path.dirname(__file__), "static", "images"), filename)
        return send_from_directory(os.path.dirname(__file__), filename)
    return "Not found", 404

# --- YOUR REMOVAL LIST ---
def is_blocked_phone(name):
    n = name.lower().strip()
    if "pova 6 neo" in n or "pova6 neo" in n:
        return True
    if "realme c75" in n:
        return True
    if "redmi" in n:
        return True
    if "tecno" in n:
        if "spark 50" in n:
            return False
        else:
            return True
    if "samsung" in n and "ultra" in n:
        return True
    if "galaxy s" in n and "ultra" in n:
        return True
    return False

def get_lipa_providers(name, price):
    if is_blocked_phone(name):
        return []
    n = name.lower()
    providers = []
    if any(x in n for x in ["tecno spark 50", "infinix", "itel", "oppo", "zti", "zte"]) and price <= 70000:
        providers.append({"name": "Mogo", "deposit_pct": 25, "weeks": 26, "note": "Tecno Spark 50 / Infinix / itel / OPPO / ZTI only - ID + 6 months M-PESA"})
    if "samsung" in n and any(x in n for x in ["a07", "a08", "a17", "a18", "a26", "a36", "a56"]):
        providers.append({"name": "Watu Credit - Watu Simu", "deposit_pct": 25, "weeks": 26, "note": "Samsung A-series - ID + Safaricom 6 months"})
    if any(x in n for x in ["samsung", "tecno spark 50", "infinix", "itel", "oppo", "vivo", "realme", "zti", "zte"]) and price <= 70000:
        if "ultra" not in n and "c75" not in n and "gt" not in n:
            providers.append({"name": "Onfon", "deposit_pct": 30, "weeks": 26, "note": "Deposit from KSh 1,000 - Dial *797# to check - Same day"})
    if "sunking" in n or "ez 1" in n or "ez 2" in n or "ez 3" in n:
        providers.append({"name": "SunKing EasyBuy", "deposit_pct": 15, "weeks": 52, "note": "SunKing EZ - KSh 2,299-3,099 deposit - KSh 55-65/day"})
    seen = set()
    uniq = []
    for p in providers:
        if p["name"] not in seen:
            seen.add(p["name"])
            uniq.append(p)
    return uniq

def is_lipa_eligible(name, price):
    return len(get_lipa_providers(name, price)) > 0

def load_products():
    products = []
    path = os.path.join(os.path.dirname(__file__), "products.csv")
    img_dir = os.path.join(os.path.dirname(__file__), "static", "images")
    root_dir = os.path.dirname(__file__)
    real_files = {}
    for d in [img_dir, root_dir]:
        if os.path.exists(d):
            for fn in os.listdir(d):
                real_files[fn.lower()] = fn
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for i, row in enumerate(reader, start=1):
                try:
                    name = row["name"]
                    price = int(row["price"])
                    blocked = is_blocked_phone(name)
                    wanted = row["image"].strip()
                    found = None
                    if os.path.exists(img_dir) and wanted in os.listdir(img_dir):
                        found = wanted
                    elif wanted.lower() in real_files:
                        found = real_files[wanted.lower()]
                    else:
                        base = wanted.rsplit(".",1)[0].lower() if "." in wanted else wanted.lower()
                        for ext in [".jpg",".jpeg",".png",".webp"]:
                            if base+ext in real_files:
                                found = real_files[base+ext]
                                break
                    img_file = urllib.parse.quote(found) if found else urllib.parse.quote(wanted)
                    order_msg = f"Hi Kova Mobiles Solution! Hope you are doing well! 😊 I saw this phone on your website and I really like it: {name} - KSh {price:,}. Is it still available? I would love to order it. Please tell me about delivery and payment. Thank you so much!"
                    wa_link = f"https://api.whatsapp.com/send?phone={WHATSAPP}&text={urllib.parse.quote(order_msg)}"
                    products.append({"id": i, "name": name, "price": price, "old": int(row["old"]), "spec": row["spec"], "img": f"/{img_file}", "lipa": is_lipa_eligible(name, price), "providers": get_lipa_providers(name, price), "blocked": blocked, "show_cart": True, "wa_link": wa_link})
                except:
                    pass
    existing_names = [p["name"].lower() for p in products]
    next_id = len(products) + 1
    new_phones = [
        {"name": "Samsung Galaxy A08 - 4GB RAM - 64GB", "price": 17499, "old": 19999, "spec": "4GB RAM - 64GB Storage - Dual SIM", "image": "samsung-a08.jpg"},
        {"name": "Samsung Galaxy A08 - 4GB RAM - 128GB", "price": 20499, "old": 22999, "spec": "4GB RAM - 128GB Storage - Dual SIM", "image": "samsung-a08.jpg"},
    ]
    for np in new_phones:
        if np["name"].lower() not in existing_names:
            wanted = np["image"]
            found = wanted.lower() in real_files and real_files[wanted.lower()] or wanted
            img_file = urllib.parse.quote(found)
            order_msg = f"Hi Kova Mobiles Solution! Hope you are doing well! 😊 I saw this phone on your website and I really like it: {np['name']} - KSh {np['price']:,}. Is it still available? I would love to order it. Please tell me about delivery and payment. Thank you so much!"
            wa_link = f"https://api.whatsapp.com/send?phone={WHATSAPP}&text={urllib.parse.quote(order_msg)}"
            products.append({"id": next_id, "name": np["name"], "price": np["price"], "old": np["old"], "spec": np["spec"], "img": f"/{img_file}", "lipa": is_lipa_eligible(np["name"], np["price"]), "providers": get_lipa_providers(np["name"], np["price"]), "blocked": False, "show_cart": True, "wa_link": wa_link})
            next_id += 1
    return products

BASE = """
<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>KOVA MOBILES SOLUTION - Best Phones in Kenya - Lipa Pole Pole Also Available</title>
<meta name="description" content="Kova Mobiles Solution - Best Phone Deals in Kenya. Original phones with 1 Year Warranty. Samsung, Tecno, Infinix, itel, OPPO, Vivo, iPhone. Lipa Pole Pole Also Available. Nairobi CBD and Kericho Town. Call 0701 788 919">
<style>
*{margin:0;padding:0;box-sizing:border-box;font-family:Arial}
body{background:#fff}
.header{background:#0f172a;color:#fff;padding:12px 12px;display:flex;justify-content:space-between;align-items:center;position:sticky;top:0;z-index:100}
.header a{color:#fff;text-decoration:none;font-weight:900;font-size:14px}
.wrap{max-width:1200px;margin:auto;padding:10px 6px 90px}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:8px}
@media(min-width:900px){.grid{grid-template-columns:repeat(4,1fr);gap:12px}}
.card{background:#fff;border-radius:8px;overflow:hidden;display:flex;flex-direction:column;color:#333;border:1px solid #f0f0f0}
.card .img-box{background:#fff;width:100%;aspect-ratio:1/1;display:flex;align-items:center;justify-content:center;overflow:hidden;padding:8px}
./* FIX - Make all phone images fit perfectly */
.product-card img,
.product img,
.card img,
img.product-image {
  width: 100% !important;
  height: 260px !important;
  object-fit: contain !important;
  object-position: center !important;
  background: #ffffff !important;
  padding: 12px !important;
  border-radius: 12px !important;
  display: block !important;
}

/* Make the card itself the same height so they line up */
.product-card,
.product,
.card {
  overflow: hidden !important;
}
.card .info{padding:6px 4px 8px;text-align:left}
.card h3{font-size:13px;line-height:1.35;text-align:left;height:36px;overflow:hidden;margin:0 0 4px;font-weight:400;color:#333;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.spec{font-size:11px;color:#999;text-align:left;line-height:1.3;height:15px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
.price{color:#000;font-weight:900;text-align:left;font-size:15px;margin-top:4px}
.price s{color:#999;font-weight:400;font-size:11px;display:block}
.stock{font-size:11px;color:green;text-align:left;margin:3px 0}
.lipa-tag{display:inline-block;background:#fef3c7;color:#92400e;font-size:10px;font-weight:700;padding:2px 6px;border-radius:10px;margin-top:3px}
.btn{display:block;background:#0f172a;color:#fff;padding:8px;border-radius:7px;text-decoration:none;font-weight:800;font-size:12px;margin-top:6px;border:none;width:100%;cursor:pointer;text-align:center}
.btn-wa{background:#25d366}
.btn-lipa{background:#f59e0b;color:#000}
.btn-cart{background:#0f172a}
.btn-order{background:#25d366;font-size:12px;padding:8px}
input{width:100%;padding:11px;margin:6px 0;border:1px solid #ddd;border-radius:8px}
.topbar{background:#38bdf8;text-align:center;padding:8px 6px;font-size:12px;font-weight:700}
.banner{background:#0f172a;color:#fff;padding:14px 10px;border-radius:10px;margin:8px 0;text-align:center}
.banner h2{font-size:16px}
.banner p{font-size:11.5px;color:#cbd5e1;margin-top:4px}
.call-bar{position:fixed;bottom:0;left:0;right:0;background:#fff;display:flex;gap:8px;padding:8px;border-top:1px solid #ddd;z-index:200}
.call-bar a{flex:1;text-align:center;padding:11px;border-radius:8px;text-decoration:none;font-weight:800;font-size:13px}
.lipa-box{background:#fff;border-radius:12px;padding:12px;margin:8px 0;border:2px solid #f59e0b}
</style></head><body>
<div class="topbar">📍 KOVA MOBILES SOLUTION | Lipa Pole Pole Also Available | Call: 0701 788 919</div>
<div class="header"><a href="/">KOVA MOBILES SOLUTION 📱</a><div><a href="/">Home</a> | <a href="/cart">Cart ({{ cart_count }})</a></div></div>
<div class="wrap">{{ content | safe }}</div>
<div class="call-bar"><a href="tel:0701788919" style="background:#0f172a;color:#fff">📞 CALL NOW</a><a href="https://api.whatsapp.com/send?phone=254701788919&text=Hello%20KOVA%20MOBILES%20SOLUTION" style="background:#25d366;color:#fff">💬 WHATSAPP</a></div>
</body></html>
"""

HOME = """
<div class="banner"><h2>🔥 Best Phone Deals in Kenya</h2><p>Original Phones • 1 Year Warranty • Delivery country wide • Lipa Pole Pole Also Available • we are located at Nairobi CBD and Kericho Town Call 0701 788 919</p></div>
<div style="background:#fef3c7;padding:10px;border-radius:10px;text-align:center;margin:8px 0"><b>📱 LIPA POLE POLE ALSO AVAILABLE</b><br><span style="font-size:12px">Tecno Spark 50, Infinix, itel, OPPO, Samsung A-series, Vivo, ZTI, SunKing EZ - Ask on WhatsApp.</span></div>
<h2 style="margin:8px 2px;font-size:15px">📱 {{ total }} Phones Available</h2>
<form method="get" action="/"><input name="q" value="{{ q }}" placeholder="Search Samsung, iPhone, Tecno..."><button class="btn" type="submit">SEARCH</button></form>
<div class="grid">{% for p in products %}
<div class="card">
<div class="img-box"><img src="{{ p.img }}" loading="lazy" alt="{{ p.name }}" onerror="this.onerror=null;this.src='https://via.placeholder.com/600x600?text=KOVA+MOBILES'"></div>
<div class="info">
<h3>{{ p.name }}</h3>
<p class="spec">{{ p.spec }}</p>
<div class="price">KSh {{ "{:,}".format(p.price) }} <s>KSh {{ "{:,}".format(p.old) }}</s></div>
{% if p.lipa %}<span class="lipa-tag">📱 Lipa Pole Pole Available</span>{% else %}<p class="stock" style="color:#999">💬 Call for Order</p>{% endif %}
<a class="btn btn-order" href="{{ p.wa_link }}">ORDER</a>
<a class="btn btn-cart" href="/add/{{ p.id }}">🛒 ADD TO CART</a>
</div></div>{% endfor %}</div>
"""

LIPA_PAGE = """
<a href="/">Back to Phones</a>
<div style="background:#fff;padding:14px;border-radius:12px;margin:10px 0;text-align:center">
<img src="{{ p.img }}" style="width:180px;height:180px;object-fit:contain" onerror="this.onerror=null;this.src='https://via.placeholder.com/300x300?text=KOVA+MOBILES'">
<h2 style="font-size:16px;margin-top:8px">{{ p.name }}</h2>
<p style="font-size:12px;color:#666">{{ p.spec }}</p>
<h3 style="margin-top:8px">Cash Price: KSh {{ "{:,}".format(p.price) }}</h3>
<p style="font-size:12px;color:green">This phone QUALIFIES for Lipa Pole Pole!</p>
</div>
<div style="background:#fef3c7;padding:14px;border-radius:12px;text-align:center;margin:10px 0;border:2px solid #f59e0b">
<h3 style="font-size:16px">LIPA POLE POLE</h3>
<p style="font-size:14px;margin-top:6px"><b>Deposit: From KSh 2,500</b></p>
<p style="font-size:14px"><b>Daily Installment: From KSh 70 / day</b></p>
<p style="font-size:12px;color:#666;margin-top:6px">Final deposit & daily amount depends on your phone, ID & M-PESA history. Confirmed on WhatsApp in 5 minutes.</p>
</div>
<div style="background:#fff;padding:14px;border-radius:12px;margin:10px 0;border:2px solid #dc2626">
<h3 style="font-size:15px;color:#dc2626;text-align:center">REQUIREMENTS - MUST HAVE FOR KYC</h3>
<p style="font-size:13px;line-height:1.8;margin-top:8px">
<b>1. Original National ID</b> - Must be yours, not someone else's<br>
<b>2. Safaricom SIM Card</b> - Registered in YOUR name, with M-PESA<br>
<b>3. ID Owner Must Be Present</b> - You must come yourself, no sending someone<br>
<b>4. Next of Kin (If Necessary)</b> - Name + Phone number of your next of kin for KYC verification<br>
</p>
<p style="font-size:12px;color:#666;background:#fef2f2;padding:8px;border-radius:8px;margin-top:8px">
<b>No ID = No Phone.</b> No Safaricom line in your name = No approval. Provider will check M-PESA history. Please bring all documents when you come.
</p>
</div>
<h3 style="margin:10px 0">Providers for THIS phone only:</h3>
{% for lp in providers %}
<div class="lipa-box">
<h3>{{ lp.name }}</h3>
<p>{{ lp.note }}</p>
<p><b>Deposit:</b> From KSh 1,500</p>
<p><b>Daily:</b> From KSh 70 / day</p>
<a class="btn btn-wa" href="https://api.whatsapp.com/send?phone={{ wa }}&text={{ lp.msg }}">Check My Deposit - WhatsApp</a>
</div>
{% endfor %}
<div style="background:#e0f2fe;padding:12px;border-radius:10px;text-align:center"><b>How it works:</b><br><span style="font-size:12px">1. Click WhatsApp  2. Send ID  3. We check your limit  4. Pay deposit  5. Take phone same day!</span></div>
"""
CART_PAGE = """
<h2>🛒 Your Cart</h2>{% if items %}{% for it in items %}
<div style="background:#fff;padding:12px;border-radius:8px;margin:8px 0;display:flex;justify-content:space-between"><div><b>{{ it.product.name }}</b><br>KSh {{ "{:,}".format(it.product.price) }} x {{ it.qty }}</div><div><a href="/remove/{{ it.product.id }}">❌ Remove</a></div></div>{% endfor %}
<h3>Total: KSh {{ "{:,}".format(total) }}</h3><a class="btn" href="/checkout">PLACE ORDER →</a>
{% else %}<p>Cart is empty. <a href="/">Go buy a phone</a></p>{% endif %}
"""
CHECKOUT = """
<h2>⚡ Quick Order - Delivery country wide</h2>
<form method="post" action="/checkout"><input name="name" placeholder="Your Full Name" required><input name="phone" placeholder="Phone e.g. 0701 788 919" required><input name="location" placeholder="Location / Estate" required>
<select name="payment" style="width:100%;padding:11px;margin:6px 0;border:1px solid #ddd;border-radius:8px"><option value="Call for Order">Call for Order - Call 0701 788 919</option><option value="Lipa Pole Pole - Onfon">Lipa Pole Pole - Onfon (if eligible)</option><option value="Lipa Pole Pole - Mogo">Lipa Pole Pole - Mogo</option><option value="Lipa Pole Pole - Watu Credit">Lipa Pole Pole - Watu (Samsung A-series)</option><option value="Lipa Pole Pole - SunKing">Lipa Pole Pole - SunKing EZ Only</option><option value="Ziidi - Save Pole Pole">Ziidi - Save Pole Pole, Buy Later</option></select>
<button class="btn" type="submit">SEND ORDER TO WHATSAPP →</button></form>
<p style="text-align:center;margin-top:12px">Call / WhatsApp: <b>0701 788 919</b></p>
"""

def get_cart():
    return session.get("cart", {})

@app.route("/")
def home():
    PRODUCTS = load_products()
    # SHOW ALL 157 PHONES - NO FILTER
    q = request.args.get("q", "").lower()
    filtered = [p for p in PRODUCTS if q in p["name"].lower()] if q else PRODUCTS
    content = render_template_string(HOME, products=filtered, q=request.args.get("q", ""), wa=WHATSAPP, wa_msg=urllib.parse.quote(WA_MSG), total=len(PRODUCTS))
    return render_template_string(BASE, content=content, cart_count=sum(get_cart().values()))

@app.route("/lipa/<int:pid>")
def lipa(pid):
    PRODUCTS = load_products()
    prod = next((p for p in PRODUCTS if p["id"] == pid), None)
    if not prod or not prod["lipa"]:
        return redirect(url_for("home"))
    providers = []
    for lp in prod["providers"]:
        msg = urllib.parse.quote(f"Hi KOVA! Hope you are doing well! I want {prod['name']} with LIPA POLE POLE via {lp['name']}. Please check if I qualify. My name is:")
        providers.append({**lp, "msg": msg})
    content = render_template_string(LIPA_PAGE, p=prod, providers=providers, wa=WHATSAPP)
    return render_template_string(BASE, content=content, cart_count=sum(get_cart().values()))

@app.route("/add/<int:pid>")
def add(pid):
    PRODUCTS = load_products()
    prod = next((p for p in PRODUCTS if p["id"] == pid), None)
    if not prod:
        return redirect(url_for("home"))
    cart = get_cart()
    cart[str(pid)] = cart.get(str(pid), 0) + 1
    session["cart"] = cart
    return redirect(url_for("cart"))

@app.route("/remove/<int:pid>")
def remove(pid):
    cart = get_cart()
    cart.pop(str(pid), None)
    session["cart"] = cart
    return redirect(url_for("cart"))

@app.route("/cart")
def cart():
    PRODUCTS = load_products()
    cart = get_cart()
    items = []
    total = 0
    for pid, qty in cart.items():
        prod = next((p for p in PRODUCTS if p["id"] == int(pid)), None)
        if prod:
            items.append({"product": prod, "qty": qty})
            total += prod["price"] * qty
    content = render_template_string(CART_PAGE, items=items, total=total)
    return render_template_string(BASE, content=content, cart_count=sum(cart.values()))

@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    if request.method == "POST":
        PRODUCTS = load_products()
        name = request.form.get("name")
        phone = request.form.get("phone")
        location = request.form.get("location")
        payment = request.form.get("payment", "Call for Order")
        cart = get_cart()
        lines = [WA_MSG, "", "--- PHONE ORDER ---"]
        total = 0
        for pid, qty in cart.items():
            prod = next((p for p in PRODUCTS if p["id"] == int(pid)), None)
            if prod:
                lines.append(f"{prod['name']} x {qty} = KSh {prod['price'] * qty}")
                total += prod["price"] * qty
        lines.append(f"TOTAL: KSh {total}")
        lines.append(f"Payment: {payment}")
        lines.append(f"Name: {name}")
        lines.append(f"Phone: {phone}")
        lines.append(f"Location: {location}")
        session["cart"] = {}
        return redirect(f"https://api.whatsapp.com/send?phone={WHATSAPP}&text={urllib.parse.quote(chr(10).join(lines))}")
    content = render_template_string(CHECKOUT)
    return render_template_string(BASE, content=content, cart_count=sum(get_cart().values()))

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
