const form = document.getElementById("reviewForm");
const statusBox = document.getElementById("status");
const results = document.getElementById("results");
const submitBtn = document.getElementById("submitBtn");

function addItems(id, items, emptyText) {
  const list = document.getElementById(id);
  list.replaceChildren();
  if (!items || items.length === 0) {
    const li = document.createElement("li");
    li.textContent = emptyText;
    list.appendChild(li);
    return;
  }
  items.forEach(item => {
    const li = document.createElement("li");
    if (typeof item === "string") li.textContent = item;
    else li.textContent = `[${item.severity || "info"}] Line ${item.line || "—"}: ${item.message || ""}`;
    list.appendChild(li);
  });
}

form.addEventListener("submit", async event => {
  event.preventDefault();
  const data = new FormData(form);
  if (!data.get("code").trim() && !document.getElementById("file").files.length) {
    statusBox.textContent = "Please paste code or choose a file.";
    return;
  }
  submitBtn.disabled = true;
  statusBox.textContent = "Reviewing your code…";
  try {
    const response = await fetch("/review", {method: "POST", body: data});
    const payload = await response.json();
    if (!response.ok) throw new Error(payload.error || "Review failed.");
    document.getElementById("score").textContent = `${payload.score ?? "--"}/100`;
    document.getElementById("summary").textContent = payload.summary || "";
    addItems("issues", payload.issues, "No issues identified by this review.");
    addItems("security", payload.security, "No matching security patterns found.");
    addItems("suggestions", payload.suggestions, "No suggestions returned.");
    document.getElementById("improved").textContent = payload.improved_code || "No replacement code provided.";
    results.classList.remove("hidden");
    statusBox.textContent = "Review completed.";
    results.scrollIntoView({behavior: "smooth"});
  } catch (error) {
    statusBox.textContent = error.message;
  } finally {
    submitBtn.disabled = false;
  }
});

document.getElementById("copyBtn").addEventListener("click", async () => {
  const text = document.getElementById("improved").textContent;
  try {
    await navigator.clipboard.writeText(text);
    statusBox.textContent = "Copied to clipboard.";
  } catch {
    statusBox.textContent = "Clipboard access was blocked by the browser.";
  }
});
