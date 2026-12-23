const form = document.querySelector("#nova");
const aviso = document.querySelector("#aviso");

form.addEventListener("submit", async (evento) => {
  evento.preventDefault();
  const dados = {
    assunto: form.assunto.value,
    minutos: Number(form.minutos.value),
  };
  const r = await fetch("/sessoes", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(dados),
  });
  const corpo = await r.json();
  aviso.textContent = r.ok ? "Registrado." : corpo.erro;
});
