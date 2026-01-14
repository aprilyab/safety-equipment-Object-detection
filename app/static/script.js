const form = document.getElementById('upload-form');
const fileInput = document.getElementById('file-input');
const fileLabel = document.getElementById('file-label');
const statusEl = document.getElementById('status');
const previewEl = document.getElementById('preview');
const resultEl = document.getElementById('result');
const loadingEl = document.getElementById('loading');
const submitBtn = document.getElementById('submit-btn');

function setStatus(message, isError = false) {
  statusEl.textContent = message;
  statusEl.style.color = isError ? '#f87171' : '#94a3b8';
}

function setPreview(file) {
  previewEl.innerHTML = '';
  const img = document.createElement('img');
  img.src = URL.createObjectURL(file);
  img.onload = () => URL.revokeObjectURL(img.src);
  previewEl.appendChild(img);
}

function setResultPlaceholder() {
  resultEl.innerHTML = '<span class="placeholder">Detection output will appear here.</span>';
}

fileInput.addEventListener('change', () => {
  const file = fileInput.files[0];
  if (!file) {
    fileLabel.textContent = 'Drop an image here or click to browse.';
    setStatus('Waiting for upload.');
    setResultPlaceholder();
    previewEl.innerHTML = '<span class="placeholder">No image selected.</span>';
    return;
  }
  fileLabel.textContent = file.name;
  setStatus('Ready to run detection.');
  setPreview(file);
});

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const file = fileInput.files[0];
  if (!file) {
    setStatus('Please select an image first.', true);
    return;
  }
  const formData = new FormData();
  formData.append('file', file);

  submitBtn.disabled = true;
  loadingEl.hidden = false;
  setStatus('Uploading and running inference...');

  try {
    const response = await fetch('/detect/', {
      method: 'POST',
      body: formData,
    });

    if (!response.ok) {
      const errorText = await response.text();
      throw new Error(errorText || 'Inference failed');
    }

    const blob = await response.blob();
    const img = document.createElement('img');
    img.src = URL.createObjectURL(blob);
    img.onload = () => URL.revokeObjectURL(img.src);
    resultEl.innerHTML = '';
    resultEl.appendChild(img);
    setStatus('Detection complete.');
  } catch (err) {
    console.error(err);
    setStatus('Error: ' + err.message, true);
    setResultPlaceholder();
  } finally {
    loadingEl.hidden = true;
    submitBtn.disabled = false;
  }
});
