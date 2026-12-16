document.addEventListener('DOMContentLoaded', () => {
  const menuToggle = document.querySelector('[data-menu-toggle]');
  const menu = document.querySelector('[data-menu]');
  if (menuToggle && menu) {
    menuToggle.addEventListener('click', () => {
      const open = menu.classList.toggle('open');
      menuToggle.setAttribute('aria-expanded', String(open));
    });
    menu.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
      menu.classList.remove('open');
      menuToggle.setAttribute('aria-expanded', 'false');
    }));
  }

  const reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
        observer.unobserve(entry.target);
      }
    }), { threshold: 0.12 });
    reveals.forEach(element => observer.observe(element));
  } else {
    reveals.forEach(element => element.classList.add('is-visible'));
  }

  const searchForm = document.querySelector('[data-location-form]');
  if (searchForm && navigator.geolocation) {
    navigator.geolocation.getCurrentPosition(position => {
      const lat = searchForm.querySelector('[data-latitude]');
      const lng = searchForm.querySelector('[data-longitude]');
      if (lat && lng) {
        lat.value = position.coords.latitude;
        lng.value = position.coords.longitude;
      }
    }, () => {}, { timeout: 4500, maximumAge: 300000 });
  }

  const input = document.querySelector('#waste-image');
  const dropzone = document.querySelector('[data-dropzone]');
  const previewWrap = document.querySelector('[data-preview-wrap]');
  const previewImage = document.querySelector('[data-image-preview]');
  const fileName = document.querySelector('[data-file-name]');
  const cameraTab = document.querySelector('[data-camera-tab]');
  const uploadTab = document.querySelector('[data-upload-tab]');
  const cameraPanel = document.querySelector('[data-camera-panel]');
  const video = document.querySelector('[data-camera-video]');
  const cameraError = document.querySelector('[data-camera-error]');
  let stream = null;
  let previewUrl = null;

  const stopCamera = () => {
    if (stream) stream.getTracks().forEach(track => track.stop());
    stream = null;
    if (video) video.srcObject = null;
  };
  const showPreview = file => {
    if (!file || !file.type.startsWith('image/') || !previewWrap || !previewImage) return;
    if (previewUrl) URL.revokeObjectURL(previewUrl);
    previewUrl = URL.createObjectURL(file);
    previewImage.src = previewUrl;
    if (fileName) fileName.textContent = file.name;
    previewWrap.hidden = false;
  };
  if (input) input.addEventListener('change', () => showPreview(input.files && input.files[0]));
  if (dropzone) {
    ['dragenter', 'dragover'].forEach(type => dropzone.addEventListener(type, event => {
      event.preventDefault();
      dropzone.classList.add('dragover');
    }));
    ['dragleave', 'drop'].forEach(type => dropzone.addEventListener(type, event => {
      event.preventDefault();
      dropzone.classList.remove('dragover');
    }));
    dropzone.addEventListener('drop', event => {
      const file = event.dataTransfer.files && event.dataTransfer.files[0];
      if (!file || !file.type.startsWith('image/')) return;
      const transfer = new DataTransfer();
      transfer.items.add(file);
      input.files = transfer.files;
      showPreview(file);
    });
  }
  if (uploadTab) uploadTab.addEventListener('click', () => {
    stopCamera();
    if (cameraPanel) cameraPanel.hidden = true;
    if (dropzone) dropzone.hidden = false;
    uploadTab.classList.add('active');
    if (cameraTab) cameraTab.classList.remove('active');
    if (input) input.click();
  });
  if (cameraTab) cameraTab.addEventListener('click', async () => {
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      if (cameraError) {
        cameraError.textContent = 'Camera capture is not available in this browser. Upload a photo instead.';
        cameraError.hidden = false;
      }
      return;
    }
    try {
      stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: { ideal: 'environment' } } });
      video.srcObject = stream;
      cameraPanel.hidden = false;
      dropzone.hidden = true;
      if (uploadTab) uploadTab.classList.remove('active');
      cameraTab.classList.add('active');
      if (cameraError) cameraError.hidden = true;
    } catch (error) {
      if (cameraError) {
        cameraError.textContent = 'Camera access was unavailable. Upload a photo instead.';
        cameraError.hidden = false;
      }
    }
  });
  const stopButton = document.querySelector('[data-stop-camera]');
  if (stopButton) stopButton.addEventListener('click', () => {
    stopCamera();
    cameraPanel.hidden = true;
    dropzone.hidden = false;
    if (uploadTab) uploadTab.classList.add('active');
    if (cameraTab) cameraTab.classList.remove('active');
  });
  const captureButton = document.querySelector('[data-capture]');
  if (captureButton) captureButton.addEventListener('click', () => {
    if (!stream || !video.videoWidth) return;
    const canvas = document.createElement('canvas');
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    canvas.getContext('2d').drawImage(video, 0, 0);
    canvas.toBlob(blob => {
      if (!blob) return;
      const file = new File([blob], 'smart-waste-capture.jpg', { type: 'image/jpeg' });
      const transfer = new DataTransfer();
      transfer.items.add(file);
      input.files = transfer.files;
      showPreview(file);
      stopCamera();
      cameraPanel.hidden = true;
      dropzone.hidden = false;
      if (uploadTab) uploadTab.classList.add('active');
      if (cameraTab) cameraTab.classList.remove('active');
    }, 'image/jpeg', .92);
  });
  window.addEventListener('pagehide', stopCamera);
});
