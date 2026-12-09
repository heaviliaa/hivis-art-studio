const products = [
  { id: "portrait", name: "Portrait Commission", price: 150, stock: 10 },
  { id: "halfbody", name: "Half-Body Commission", price: 300, stock: 8 },
  { id: "fullbody", name: "Full-Body Commission", price: 500, stock: 5 },
  { id: "chibi", name: "Chibi Commission", price: 200, stock: 12 }
];

const quantityInputs = [...document.querySelectorAll(".quantity")];
const summaryItems = document.getElementById("summary-items");
const estimatedTotal = document.getElementById("estimated-total");
const orderMessage = document.getElementById("order-message");
const orderButton = document.getElementById("place-order");
const peso = amount => "₱" + amount.toLocaleString("en-PH");

function getQuantities() {
  const quantities = {};
  quantityInputs.forEach(input => {
    quantities[input.dataset.id] = Math.max(0, Number.parseInt(input.value, 10) || 0);
  });
  return quantities;
}

function renderSummary() {
  const quantities = getQuantities();
  const chosen = products.filter(product => quantities[product.id] > 0);
  if (!chosen.length) {
    summaryItems.innerHTML = '<p class="empty-state">Your chosen commissions will appear here.</p>';
    estimatedTotal.textContent = peso(0);
    return;
  }
  let estimate = 0;
  summaryItems.innerHTML = chosen.map(product => {
    const subtotal = product.price * quantities[product.id];
    estimate += subtotal;
    return `<div class="summary-row"><span>${product.name}<small>${quantities[product.id]} × ${peso(product.price)}</small></span><b>${peso(subtotal)}</b></div>`;
  }).join("");
  estimatedTotal.textContent = peso(estimate);
}

quantityInputs.forEach(input => input.addEventListener("input", () => {
  const product = products.find(item => item.id === input.dataset.id);
  let value = Number.parseInt(input.value, 10);
  if (!Number.isFinite(value) || value < 0) value = 0;
  if (value > product.stock) value = product.stock;
  input.value = value;
  orderMessage.textContent = "";
  orderMessage.className = "order-message";
  renderSummary();
}));

orderButton.addEventListener("click", async () => {
  const quantities = getQuantities();
  if (Object.values(quantities).every(qty => qty === 0)) {
    orderMessage.textContent = "Please select at least one commission first.";
    orderMessage.className = "order-message error";
    return;
  }

  orderButton.disabled = true;
  orderButton.innerHTML = "Processing with COBOL…";
  orderMessage.textContent = "";
  try {
    const response = await fetch("/api/order", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ quantities })
    });
    const result = await response.json();
    if (!response.ok || !result.success) throw new Error(result.message || "Order could not be processed.");

    summaryItems.innerHTML = result.items.map(item =>
      `<div class="summary-row"><span>${item.name}<small>${item.quantity} × ${peso(item.unit_price)}</small></span><b>${peso(item.subtotal)}</b></div>`
    ).join("");
    estimatedTotal.textContent = peso(result.total);
    orderMessage.textContent = `✓ ${result.message} Total: ${peso(result.total)}.`;
    orderMessage.className = "order-message success";
  } catch (error) {
    orderMessage.textContent = error.message;
    orderMessage.className = "order-message error";
  } finally {
    orderButton.disabled = false;
    orderButton.innerHTML = 'Calculate my order <span>↗</span>';
  }
});

renderSummary();
