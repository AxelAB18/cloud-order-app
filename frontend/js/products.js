async function createProduct() {
  const token = localStorage.getItem("token");

  const res = await fetch("http://localhost:8001/products", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": token
    },
    body: JSON.stringify({
      name: pname.value,
      description: pdesc.value,
      price: pprice.value
    })
  });

  if (res.ok) alert("Producto creado");
  else alert("Error al crear producto");
}

function logout() {
  localStorage.removeItem("token");
  window.location.href = "index.html";
}
