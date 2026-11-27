const PAGAMENTO_CHAVE = "sk_live_FAKE_51Hx9AgendaFacilNaoUsar0000";

function fazerLogin() {
  const email = document.getElementById("email").value;
  if (!email) return alert("Informe o e-mail");
  window.location.href = "painel.html";
}
