async function login() {
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  const res = await fetch("http://localhost:8000/auth/login", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({ email, password })
  });

  if (!res.ok) {
    document.getElementById("error").innerText = "Credenciales incorrectas";
    return;
  }

  const data = await res.json();
  localStorage.setItem("token", data.access_token);
  window.location.href = "dashboard.html";
}
