from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>STVC New Year Treats Mobile</title>
  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0;
      padding: 16px;
      font-family: sans-serif;
      background: #fff7ed;
      color: #292524;
      overflow-x: hidden;
    }
    .container {
      max-width: 480px;
      margin: 0 auto;
      background: #ffffff;
      border-radius: 16px;
      padding: 18px;
      box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
    }
    h1 {
      margin: 0 0 6px;
      font-size: 1.35rem;
      color: #9a3412;
    }
    p.sub {
      margin: 0 0 16px;
      font-size: 0.9rem;
      color: #57534e;
    }
    .item {
      border: 1px solid #fed7aa;
      border-radius: 12px;
      padding: 12px;
      margin-bottom: 12px;
      background: #fffaf5;
    }
    .item-head {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      margin-bottom: 8px;
      font-weight: bold;
    }
    .price { color: #c2410c; }
    input[type="number"] {
      width: 100%;
      min-height: 44px;
      padding: 10px 12px;
      font-size: 1rem;
      border: 1px solid #d6d3d1;
      border-radius: 10px;
    }
    .error {
      margin-top: 6px;
      font-size: 0.85rem;
      color: #dc2626;
      font-weight: bold;
      display: none;
    }
    .summary {
      margin-top: 16px;
      padding-top: 14px;
      border-top: 2px dashed #fdba74;
    }
    .row {
      display: flex;
      justify-content: space-between;
      margin-bottom: 8px;
      font-size: 0.98rem;
    }
    .total {
      font-size: 1.2rem;
      font-weight: bold;
      color: #9a3412;
    }
    .promo-note {
      font-size: 0.82rem;
      color: #78716c;
      margin-top: 6px;
    }
    button.reset-btn {
      width: 100%;
      min-height: 46px;
      margin-top: 14px;
      border: none;
      border-radius: 12px;
      background: #ea580c;
      color: #fff;
      font-size: 1rem;
      font-weight: bold;
      cursor: pointer;
    }
  </style>
</head>
<body>
  <div class="container">
    <h1>STVC New Year Treats Mobile</h1>
    <p class="sub">สั่งขนมปีใหม่ (ยอดรวมตั้งแต่ 500 บาทขึ้นไป ลด 10%)</p>

    <div class="item">
      <div class="item-head">
        <span>เค้กเนยสด</span>
        <span class="price">120 บาท</span>
      </div>
      <input id="cakeQty" type="number" step="1" value="0" oninput="calculate()" />
      <div id="cakeErr" class="error">กรุณากรอกจำนวนเป็นจำนวนเต็มบวก (มากกว่า 0)</div>
    </div>

    <div class="item">
      <div class="item-head">
        <span>คุกกี้เนย</span>
        <span class="price">80 บาท</span>
      </div>
      <input id="cookieQty" type="number" step="1" value="0" oninput="calculate()" />
      <div id="cookieErr" class="error">กรุณากรอกจำนวนเป็นจำนวนเต็มบวก (มากกว่า 0)</div>
    </div>

    <div class="summary">
      <div class="row">
        <span>ยอดรวมก่อนลด</span>
        <span id="subtotal">0.00 บาท</span>
      </div>
      <div class="row">
        <span>ส่วนลด (10% เมื่อครบ 500 บาท)</span>
        <span id="discount">0.00 บาท</span>
      </div>
      <div class="row total">
        <span>ยอดสุทธิ</span>
        <span id="netTotal">0.00 บาท</span>
      </div>
      <div class="promo-note">* หากกรอกจำนวนติดลบหรือ 0 ระบบจะแจ้งเตือนและไม่นำยอดนั้นมาคำนวณ</div>
    </div>

    <button class="reset-btn" type="button" onclick="resetForm()">ล้างรายการ</button>
  </div>

  <script>
    function validateQty(inputEl, errEl) {
      const val = Number(inputEl.value);
      if (!Number.isInteger(val) || val <= 0) {
        errEl.style.display = "block";
        return 0;
      }
      errEl.style.display = "none";
      return val;
    }

    function calculate() {
      const cakeInput = document.getElementById("cakeQty");
      const cookieInput = document.getElementById("cookieQty");
      const cakeErr = document.getElementById("cakeErr");
      const cookieErr = document.getElementById("cookieErr");

      const cakeQty = validateQty(cakeInput, cakeErr);
      const cookieQty = validateQty(cookieInput, cookieErr);

      const subtotal = (cakeQty * 120) + (cookieQty * 80);
      const discount = subtotal >= 500 ? subtotal * 0.10 : 0;
      const netTotal = subtotal - discount;

      document.getElementById("subtotal").textContent = subtotal.toFixed(2) + " บาท";
      document.getElementById("discount").textContent = discount.toFixed(2) + " บาท";
      document.getElementById("netTotal").textContent = netTotal.toFixed(2) + " บาท";
    }

    function resetForm() {
      document.getElementById("cakeQty").value = 0;
      document.getElementById("cookieQty").value = 0;
      calculate();
    }

    calculate();
  </script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE)

if __name__ == "__main__":
    app.run(debug=True)
