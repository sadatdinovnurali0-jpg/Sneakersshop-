from http.server import BaseHTTPRequestHandler, HTTPServer
import threading

site = r"""
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>sneakersshop</title>
<style>
*{box-sizing:border-box}
body{font-family:Arial,sans-serif;margin:0;background:#fafafa;color:#111}
header{position:sticky;top:0;background:#111;color:#fff;padding:18px 20px;display:flex;justify-content:space-between;align-items:center;z-index:10}
.logo{font-size:24px;font-weight:bold;letter-spacing:1px}
.hero{padding:36px 20px 10px;text-align:center}
.hero h1{font-size:34px;margin:0}
.hero p{color:#666}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:20px;padding:20px;max-width:1100px;margin:auto}
.card{background:#fff;border-radius:20px;overflow:hidden;box-shadow:0 4px 20px rgba(0,0,0,.08)}
.card img{width:100%;height:200px;object-fit:cover;display:block}
.info{padding:16px}
.info h3{margin:0 0 6px}
.price{font-size:20px;font-weight:bold;margin:0 0 12px}
.sizes{display:flex;flex-wrap:wrap;gap:6px}
.sizes button{padding:9px 12px;border:1px solid #ddd;background:#fff;border-radius:10px;cursor:pointer}
.sizes button.active{background:#111;color:#fff;border-color:#111}
.add{margin-top:14px;width:100%;padding:14px;background:#111;color:#fff;border:0;border-radius:12px;font-size:16px;cursor:pointer}
.cart{max-width:1100px;margin:0 auto 30px;padding:0 20px}
.cart-box{background:#fff;border-radius:20px;padding:20px;box-shadow:0 4px 20px rgba(0,0,0,.08)}
.item{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:10px 0;border-bottom:1px solid #eee}
.remove{background:#fff;border:1px solid #ddd;border-radius:10px;padding:8px 12px;cursor:pointer}
.order{display:block;text-align:center;background:#25D366;color:#fff;padding:16px;border-radius:14px;text-decoration:none;font-size:18px;font-weight:bold;margin-top:14px}
</style>
</head>
<body>
<header><div class="logo">sneakersshop</div><div>Корзина: <span id="count">0</span></div></header>
<div class="hero"><h1>Кроссовки</h1><p>Выберите пару и размер от 39 до 45</p></div>
<div class="grid" id="products"></div>
<div class="cart"><div class="cart-box">
<h2>Корзина</h2>
<div id="items">Пока пусто</div>
<p><b>Итого: <span id="total">0</span> тг</b></p>
<a class="order" id="order" href="#" target="_blank">Заказать в WhatsApp</a>
</div></div>
<script>
const phone = "0000";
const products = [
 {name:" Nike Air Force 1", price:59990, img:"https://carbon38.com/cdn/shop/products/nike-315115112-whiwhi-nike-nike-air-force-1-07-accessories-color-white-white-0343_efba7645-f728-44cb-8010-c489170bc7c9.jpg?v=1666903087&width=1000"},
 {name:" Nike Air Jordan", price:45990, img:"https://media.about.nike.com/img/29cc23e2-5729-4309-8485-d2e68eedae70/jordanbrand-retropreview-sp24-aj1hiog-bq4422-161-b.jpg"},
 {name:" Nike Blazer", price:83990, img:"https://image-cdn.hypb.st/https%3A%2F%2Fs3.store.hypebeast.com%2Fmedia%2Fimage%2F55%2F17%2FShoes-1-1-27cff.jpg?fit=max&w=2160&q=90"},
 {name:"The Gallerist", price:129990, img:"https://thegallerist.co/cdn/shop/files/GEN-DarkBlueUnsigned_Lifestyle_FrontPair.jpg?v=1792696632&width=832"},
 {name:" Gucci", price:159990, img:"https://media.neimanmarcus.com/f_auto,q_auto,b_auto,c_pad/w_1200,h_1500/01/nm_4843926_100189_m"}
];
let cart = [];
let chosen = {};
function money(n){ return n.toString().replace(/\B(?=(\d{3})+(?!\d))/g, " "); }
const box = document.getElementById("products");
products.forEach(function(p, i){
  let sizes = "";
  for(let s = 39; s <= 45; s++){
    sizes += '<button onclick="chooseSize(' + i + ',' + s + ',this)">' + s + '</button>';
  }
  box.innerHTML += '<div class="card"><img src="' + p.img + '"><div class="info"><h3>' + p.name + '</h3><p class="price">' + money(p.price) + ' тг</p><div class="sizes">' + sizes + '</div><button class="add" onclick="addToCart(' + i + ')">В корзину</button></div></div>';
});
function chooseSize(i, s, btn){
  chosen[i] = s;
  btn.parentNode.querySelectorAll("button").forEach(function(b){ b.classList.remove("active"); });
  btn.classList.add("active");
}
function addToCart(i){
  if(!chosen[i]){ alert("Сначала выберите размер"); return; }
  cart.push({name:products[i].name, price:products[i].price, size:chosen[i]});
  showCart();
}
function removeFromCart(i){
  cart.splice(i, 1);
  showCart();
}
function showCart(){
  let total = 0;
  let text = "";
  let message = "Здравствуйте! Хочу заказать:\n";
  cart.forEach(function(item, i){
    total += item.price;
    text += '<div class="item"><span>' + item.name + ', размер ' + item.size + ' - ' + money(item.price) + ' тг</span><button class="remove" onclick="removeFromCart(' + i + ')">Убрать</button></div>';
    message += item.name + ", размер " + item.size + " - " + money(item.price) + " тг\n";
  });
  message += "Итого: " + money(total) + " тг";
  document.getElementById("items").innerHTML = text || "Пока пусто";
  document.getElementById("total").innerText = money(total);
  document.getElementById("count").innerText = cart.length;
  document.getElementById("order").href = "https://wa.me/" + phone + "?text=" + encodeURIComponent(message);
}
</script>
</body>
</html>
"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(site.encode("utf-8"))
    def log_message(self, format, *args):
        pass

server = HTTPServer(("0.0.0.0", 8000), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
print("Сайт, сервер запущен: http://localhost:8000")
