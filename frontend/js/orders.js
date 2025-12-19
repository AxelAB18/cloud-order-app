async function createOrder() {
  const token = localStorage.getItem("token");

  const res = await fetch("http://localhost:8002/orders", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": token
    },
    body: JSON.stringify({
      product_id: productId.value,
      quantity: quantity.value
    })
  });

  if (res.ok) alert("Orden creada");
  else alert("Error al crear orden");
}
