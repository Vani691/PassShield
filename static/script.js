const passwordInput = document.getElementById("passwordInput");
const toggleVisibility = document.getElementById("toggleVisibility");
const meterFill = document.getElementById("meterFill");
const strengthLabel = document.getElementById("strengthLabel");
const scoreText = document.getElementById("scoreText");
const entropyValue = document.getElementById("entropyValue");
const crackTimeValue = document.getElementById("crackTimeValue");
const lengthValue = document.getElementById("lengthValue");
const checklistItems = document.querySelectorAll("#checklist li");
const suggestionsList = document.getElementById("suggestions");

const genLength = document.getElementById("genLength");
const genLengthLabel = document.getElementById("genLengthLabel");
const genSymbols = document.getElementById("genSymbols");
const generatedOutput = document.getElementById("generatedOutput");
const generateBtn = document.getElementById("generateBtn");
const copyBtn = document.getElementById("copyBtn");
const useBtn = document.getElementById("useBtn");

let lastGenerated = "";

toggleVisibility.addEventListener("click", () => {
  const isPassword = passwordInput.type === "password";
  passwordInput.type = isPassword ? "text" : "password";
  toggleVisibility.textContent = isPassword ? "Hide" : "Show";
});

async function evaluatePassword(pwd) {
  if (!pwd) {
    meterFill.style.width = "0%";
    strengthLabel.textContent = "Waiting for input";
    strengthLabel.style.color = "#f3f4f6";
    scoreText.textContent = "0 / 100";
    entropyValue.textContent = "0 bits";
    crackTimeValue.textContent = "Instant";
    lengthValue.textContent = "0 chars";
    checklistItems.forEach((li) => li.classList.remove("pass"));
    suggestionsList.innerHTML = "<li>Start typing a password above or generate one using the secure generator.</li>";
    return;
  }

  try {
    const res = await fetch("/api/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ password: pwd }),
    });
    const data = await res.json();
    updateUI(data);
  } catch (err) {
    console.error("Analysis failed:", err);
  }
}

function updateUI(data) {
  meterFill.style.width = `${data.score}%`;
  meterFill.style.background = data.color;
  strengthLabel.textContent = data.label;
  strengthLabel.style.color = data.color;
  scoreText.textContent = `${data.score} / 100`;
  entropyValue.textContent = `${data.entropy} bits`;
  crackTimeValue.textContent = data.crack_time;
  lengthValue.textContent = `${data.length} chars`;

  checklistItems.forEach((li) => {
    const key = li.getAttribute("data-check");
    li.classList.toggle("pass", Boolean(data.checks[key]));
  });

  suggestionsList.innerHTML = "";
  data.suggestions.forEach((msg) => {
    const li = document.createElement("li");
    li.textContent = msg;
    suggestionsList.appendChild(li);
  });
}

passwordInput.addEventListener("input", () => {
  evaluatePassword(passwordInput.value);
});

genLength.addEventListener("input", () => {
  genLengthLabel.textContent = genLength.value;
});

generateBtn.addEventListener("click", async () => {
  try {
    const url = `/api/generate?length=${genLength.value}&symbols=${genSymbols.checked}`;
    const res = await fetch(url);
    const data = await res.json();
    lastGenerated = data.password;
    generatedOutput.textContent = lastGenerated;
  } catch (err) {
    console.error("Generation failed:", err);
  }
});

copyBtn.addEventListener("click", async () => {
  if (!lastGenerated) return;
  await navigator.clipboard.writeText(lastGenerated);
  copyBtn.textContent = "Copied!";
  setTimeout(() => (copyBtn.textContent = "Copy"), 1500);
});

useBtn.addEventListener("click", () => {
  if (!lastGenerated) return;
  passwordInput.value = lastGenerated;
  passwordInput.type = "text";
  toggleVisibility.textContent = "Hide";
  evaluatePassword(lastGenerated);
});
