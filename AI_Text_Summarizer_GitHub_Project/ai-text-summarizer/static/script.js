const input = document.getElementById("inputText");
const fileInput = document.getElementById("fileInput");
const inputCount = document.getElementById("inputCount");
const fileName = document.getElementById("fileName");
const summarizeBtn = document.getElementById("summarizeBtn");
const buttonText = document.getElementById("buttonText");
const statusEl = document.getElementById("status");
const resultPanel = document.getElementById("resultPanel");
const summaryOutput = document.getElementById("summaryOutput");

function wordCount(value) {
  const trimmed = value.trim();
  return trimmed ? trimmed.split(/\s+/).length : 0;
}
function updateInputCount() {
  inputCount.textContent = `${wordCount(input.value)} words`;
}
input.addEventListener("input", updateInputCount);

fileInput.addEventListener("change", () => {
  const file = fileInput.files[0];
  fileName.textContent = file ? `Selected: ${file.name}` : "";
});

document.getElementById("clearBtn").addEventListener("click", () => {
  input.value = "";
  fileInput.value = "";
  fileName.textContent = "";
  statusEl.textContent = "";
  resultPanel.classList.add("hidden");
  updateInputCount();
});

summarizeBtn.addEventListener("click", async () => {
  statusEl.textContent = "";
  if (!input.value.trim() && !fileInput.files.length) {
    statusEl.textContent = "Please enter text or upload a TXT/PDF document.";
    input.focus();
    return;
  }

  const formData = new FormData();
  formData.append("text", input.value);
  formData.append("format", document.getElementById("summaryFormat").value);
  if (fileInput.files[0]) formData.append("file", fileInput.files[0]);

  summarizeBtn.disabled = true;
  buttonText.textContent = "Generating...";
  resultPanel.classList.add("hidden");

  try {
    const response = await fetch("/api/summarize", { method: "POST", body: formData });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Unable to generate summary.");
    summaryOutput.textContent = data.summary;
    document.getElementById("resultMeta").textContent =
      `${data.format[0].toUpperCase()}${data.format.slice(1)} summary`;
    document.getElementById("summaryCount").textContent = `${data.summary_words} words`;
    inputCount.textContent = `${data.original_words} words`;
    resultPanel.classList.remove("hidden");
  } catch (error) {
    statusEl.textContent = error.message;
  } finally {
    summarizeBtn.disabled = false;
    buttonText.textContent = "Generate summary";
  }
});

document.getElementById("copyBtn").addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(summaryOutput.textContent);
    document.getElementById("copyBtn").textContent = "Copied!";
    setTimeout(() => document.getElementById("copyBtn").textContent = "Copy summary", 1500);
  } catch {
    statusEl.textContent = "Clipboard access was blocked by your browser.";
  }
});
