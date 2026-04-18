const apiBase = "";

function byId(id) {
  return document.getElementById(id);
}

async function api(path, method = "GET", body = null) {
  const options = { method, headers: { "Content-Type": "application/json" } };
  if (body) options.body = JSON.stringify(body);
  const res = await fetch(`${apiBase}${path}`, options);
  const json = await res.json();
  if (!res.ok) throw new Error(JSON.stringify(json));
  return json;
}

function setupLoginPage() {
  const loginForm = byId("loginForm");
  const registerForm = byId("registerForm");
  const output = byId("authOutput");
  if (!loginForm || !registerForm || !output) return;

  loginForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    try {
      const data = await api("/api/login", "POST", {
        username: byId("loginUsername").value,
        password: byId("loginPassword").value,
      });

      output.textContent = `Login success:\n${JSON.stringify(data, null, 2)}`;
    } catch (err) {
      output.textContent = `Login failed: ${err.message}`;
    }
  });

  registerForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    try {
      const data = await api("/api/register", "POST", {
        username: byId("regUsername").value,
        email: byId("regEmail").value,
        password: byId("regPassword").value,
      });
      output.textContent = `Registration success:\n${JSON.stringify(data, null, 2)}`;
    } catch (err) {
      output.textContent = `Registration failed: ${err.message}`;
    }
  });
}

setupLoginPage();
