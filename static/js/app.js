/**
 * VisualPulse AI - Multimodal Visual Intelligence Platform
 * Production AI SaaS Frontend Controller
 */

// --- Global SPA Navigation & Dropdown Functions ---
window.switchView = function(viewId) {
    document.querySelectorAll('.view-slide').forEach(el => el.classList.remove('active'));
    document.querySelectorAll('.nav-tab-btn').forEach(el => el.classList.remove('active'));

    const targetView = document.getElementById(viewId);
    if (targetView) targetView.classList.add('active');

    if (viewId === 'dashboardView') {
        const t = document.getElementById('tabDashboard');
        if (t) t.classList.add('active');
        if (window.stopCameraStream) window.stopCameraStream();
    } else if (viewId === 'liveStreamView') {
        const t = document.getElementById('tabLiveStream');
        if (t) t.classList.add('active');
        if (window.startCameraStream) window.startCameraStream();
    } else if (viewId === 'historyView') {
        const t = document.getElementById('tabHistory');
        if (t) t.classList.add('active');
        if (window.stopCameraStream) window.stopCameraStream();
        if (window.fetchHistoryViewList) window.fetchHistoryViewList();
    } else if (viewId === 'reportsView') {
        const t = document.getElementById('tabReports');
        if (t) t.classList.add('active');
        if (window.stopCameraStream) window.stopCameraStream();
    }
};

window.toggleProfileDropdown = function() {
    const menu = document.getElementById('profileDropdownMenu');
    if (menu) menu.classList.toggle('hidden');
};

document.addEventListener('click', (e) => {
    const container = document.querySelector('.profile-dropdown-container');
    if (container && !container.contains(e.target)) {
        const menu = document.getElementById('profileDropdownMenu');
        if (menu && !menu.classList.contains('hidden')) {
            menu.classList.add('hidden');
        }
    }
});

window.openModal = function(modalId) {
    const el = document.getElementById(modalId);
    if (el) {
        el.classList.remove('hidden');
        const loginErr = document.getElementById('loginError');
        const regErr = document.getElementById('regError');
        if (loginErr) loginErr.style.display = 'none';
        if (regErr) regErr.style.display = 'none';
        if (modalId === 'compareModal' && window.renderCompareGrid) {
            window.renderCompareGrid();
        }
        if (modalId === 'adminCatalogModal' && window.loadAdminCatalogList) {
            window.loadAdminCatalogList();
        }
    }
};

window.closeModal = function(modalId) {
    const el = document.getElementById(modalId);
    if (el) el.classList.add('hidden');
};

window.switchAuthModal = function(targetModalId) {
    window.closeModal('loginModal');
    window.closeModal('registerModal');
    window.openModal(targetModalId);
};

window.handleBackdropClick = function(event, modalId) {
    if (event.target && event.target.id === modalId) {
        window.closeModal(modalId);
    }
};

window.handleLogin = async function(event) {
    event.preventDefault();
    const usernameInput = document.getElementById('loginUsername').value.trim();
    const passwordInput = document.getElementById('loginPassword').value.trim();
    const errorEl = document.getElementById('loginError');
    if (errorEl) errorEl.style.display = 'none';

    if (!usernameInput || !passwordInput) {
        if (errorEl) {
            errorEl.textContent = 'Please enter your username/email and password.';
            errorEl.style.display = 'block';
        }
        return;
    }

    try {
        const res = await fetch('/api/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username: usernameInput, password: passwordInput })
        });
        const data = await res.json();
        if (data.status === 'success') {
            window.closeModal('loginModal');
            window.location.reload();
        } else if (errorEl) {
            errorEl.textContent = data.message || 'Invalid login credentials.';
            errorEl.style.display = 'block';
        }
    } catch (err) {
        if (errorEl) {
            errorEl.textContent = 'Server connection error. Please try again.';
            errorEl.style.display = 'block';
        }
    }
};

window.handleRegister = async function(event) {
    event.preventDefault();
    const username = document.getElementById('regUsername').value.trim();
    const password = document.getElementById('regPassword').value;
    const errorEl = document.getElementById('regError');
    if (errorEl) errorEl.style.display = 'none';

    try {
        const res = await fetch('/api/register', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, password })
        });
        const data = await res.json();
        if (data.status === 'success') {
            window.closeModal('registerModal');
            window.location.reload();
        } else if (errorEl) {
            errorEl.textContent = data.message || 'Registration failed.';
            errorEl.style.display = 'block';
        }
    } catch (err) {
        if (errorEl) {
            errorEl.textContent = 'Server connection error.';
            errorEl.style.display = 'block';
        }
    }
};

window.handleLogout = async function() {
    await fetch('/api/logout', { method: 'POST' });
    window.location.reload();
};

window.copyFeatureVector = function(vectorJsonStr) {
    navigator.clipboard.writeText(vectorJsonStr).then(() => {
        alert("Feature vector copied to clipboard!");
    }).catch(err => {
        console.error("Could not copy vector:", err);
    });
};

window.toggleVectorCollapse = function() {
    const el = document.getElementById('vectorCollapseContainer');
    const icon = document.getElementById('vectorToggleIcon');
    const text = document.getElementById('vectorToggleText');
    if (!el) return;
    if (el.classList.contains('hidden')) {
        el.classList.remove('hidden');
        if (icon) icon.className = 'fa-solid fa-chevron-up';
        if (text) text.textContent = 'Collapse Vector ▲';
    } else {
        el.classList.add('hidden');
        if (icon) icon.className = 'fa-solid fa-chevron-down';
        if (text) text.textContent = 'View Feature Vector ▼';
    }
};

// --- Global State & Utilities ---

window.compareItemsList = JSON.parse(localStorage.getItem('visualpulse_compare') || '[]');

window.updateCompareBadge = function() {
    const el = document.getElementById('compareCount');
    if (el) el.textContent = window.compareItemsList.length;
};

window.addToCompare = function(itemJsonEscaped) {
    try {
        const item = typeof itemJsonEscaped === 'string' ? JSON.parse(decodeURIComponent(itemJsonEscaped)) : itemJsonEscaped;
        const exists = window.compareItemsList.some(i => i.id === item.id || i.title === item.title);
        if (!exists) {
            window.compareItemsList.push(item);
            localStorage.setItem('visualpulse_compare', JSON.stringify(window.compareItemsList));
            window.updateCompareBadge();
            alert(`Added "${item.title}" to product comparison!`);
        } else {
            alert(`"${item.title}" is already in your comparison list.`);
        }
    } catch (err) {
        console.error("addToCompare error:", err);
    }
};

window.clearCompareList = function() {
    window.compareItemsList = [];
    localStorage.removeItem('visualpulse_compare');
    window.updateCompareBadge();
    window.renderCompareGrid();
};

window.renderCompareGrid = function() {
    const grid = document.getElementById('compareGrid');
    if (!grid) return;
    if (window.compareItemsList.length === 0) {
        grid.innerHTML = '<p style="color:var(--text-muted); font-size:0.85rem; grid-column: 1/-1; text-align:center; padding:20px;">No items selected for comparison. Click "Add to Compare" on product cards!</p>';
        return;
    }

    grid.innerHTML = window.compareItemsList.map(item => `
        <div style="background:rgba(255,255,255,0.03); border:1px solid rgba(255,255,255,0.1); border-radius:10px; padding:12px; display:flex; flex-direction:column; justify-content:space-between;">
            <div>
                <img src="${item.image_url}" alt="${item.title}" style="width:100%; height:140px; object-fit:contain; border-radius:6px; background:#000; margin-bottom:8px;">
                <h4 style="font-size:0.88rem; color:#fff; margin-bottom:4px;">${item.title}</h4>
                <div style="font-size:0.8rem; color:#38bdf8; font-weight:700; margin-bottom:6px;">${item.price || '$' + item.live_price}</div>
                <div style="font-size:0.75rem; color:#10b981; margin-bottom:4px;"><i class="fa-solid fa-bullseye"></i> ${item.match_score || 95}% Similarity Score</div>
                <div style="font-size:0.75rem; color:var(--text-muted);"><i class="fa-solid fa-store"></i> ${item.marketplace || 'Store'}</div>
            </div>
            <a href="${item.live_buy_link || item.store_url || '#'}" target="_blank" class="btn btn-primary btn-sm" style="margin-top:10px; text-align:center;">View Product <i class="fa-solid fa-arrow-up-right-from-square"></i></a>
        </div>
    `).join('');
};

window.startVoiceSearch = function() {
    const btn = document.getElementById('voiceSearchBtn');
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
        alert("Voice search speech recognition is not supported on this browser. Please use Google Chrome or Microsoft Edge.");
        return;
    }

    const recognition = new SpeechRecognition();
    recognition.lang = 'en-US';
    recognition.interimResults = false;

    if (btn) btn.innerHTML = '<i class="fa-solid fa-microphone fa-spin" style="color:#10b981;"></i> Listening...';

    recognition.onresult = (event) => {
        const transcript = event.results[0][0].transcript.toLowerCase();
        if (btn) btn.innerHTML = '<i class="fa-solid fa-microphone" style="color:#ef4444;"></i> Voice AI';
        
        // Voice command routing
        const categories = ["watch", "car", "sneaker", "phone", "bag", "camera", "headphone", "chair", "laptop", "sunglass", "drone"];
        const matched = categories.find(cat => transcript.includes(cat));

        const synth = window.SpeechSynthesis ? window.speechSynthesis : null;
        if (matched) {
            if (synth) synth.speak(new SpeechSynthesisUtterance(`Searching for ${matched} catalog recommendations`));
            alert(`Voice Search query detected: "${transcript}". Filtering catalog...`);
            // Filter sample chips or trigger search
            const chips = document.querySelectorAll('.sample-chip');
            chips.forEach(c => {
                if (c.textContent.toLowerCase().includes(matched)) {
                    c.click();
                }
            });
        } else {
            if (synth) synth.speak(new SpeechSynthesisUtterance(`Voice input received: ${transcript}`));
            alert(`Voice input recognized: "${transcript}"`);
        }
    };

    recognition.onerror = (err) => {
        if (btn) btn.innerHTML = '<i class="fa-solid fa-microphone" style="color:#ef4444;"></i> Voice AI';
        console.warn("Voice search notice:", err.error);
    };

    recognition.onend = () => {
        if (btn) btn.innerHTML = '<i class="fa-solid fa-microphone" style="color:#ef4444;"></i> Voice AI';
    };

    recognition.start();
};

window.handleAdminAddCatalog = async function(event) {
    event.preventDefault();
    const item_id = document.getElementById('adminCatId').value.trim();
    const title = document.getElementById('adminCatTitle').value.trim();
    const category = document.getElementById('adminCatCategory').value.trim();
    const price = parseFloat(document.getElementById('adminCatPrice').value);
    const brand = document.getElementById('adminCatBrand').value.trim();
    const image_url = document.getElementById('adminCatImage').value.trim();

    try {
        const res = await fetch('/api/admin/catalog', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ item_id, title, category, price, brand, image_url })
        });
        const data = await res.json();
        if (data.status === 'success') {
            alert("✅ New catalog product successfully added to SQLite database!");
            window.loadAdminCatalogList();
        } else {
            alert("Error: " + data.message);
        }
    } catch (err) {
        alert("Failed to save catalog item: " + err.message);
    }
};

window.loadAdminCatalogList = async function() {
    const listEl = document.getElementById('adminCatalogList');
    if (!listEl) return;
    try {
        const res = await fetch('/api/admin/catalog');
        const data = await res.json();
        if (data.status === 'success' && data.catalog) {
            listEl.innerHTML = data.catalog.map(cat => `
                <div style="display:flex; justify-content:space-between; align-items:center; background:rgba(255,255,255,0.02); padding:6px 10px; border-radius:6px; border:1px solid rgba(255,255,255,0.06);">
                    <div>
                        <strong style="color:#fff;">${cat.title}</strong>
                        <span style="color:var(--text-muted); font-size:0.75rem; margin-left:8px;">(${cat.category} • $${cat.price})</span>
                    </div>
                    <button onclick="deleteAdminCatalog('${cat.id}')" style="background:transparent; border:none; color:#ef4444; cursor:pointer; font-size:0.8rem;"><i class="fa-solid fa-trash"></i></button>
                </div>
            `).join('');
        }
    } catch (err) {
        console.warn("Could not load admin catalog:", err);
    }
};

window.deleteAdminCatalog = async function(itemId) {
    if (!confirm("Are you sure you want to delete this catalog item from the SQLite database?")) return;
    try {
        await fetch(`/api/admin/catalog/${itemId}`, { method: 'DELETE' });
        window.loadAdminCatalogList();
    } catch (err) {
        alert("Failed to delete catalog item.");
    }
};


document.addEventListener('DOMContentLoaded', () => {
    const dropZone = document.getElementById('dropZone');
    const fileInput = document.getElementById('fileInput');
    const previewContainer = document.getElementById('previewContainer');
    const imagePreview = document.getElementById('imagePreview');
    const dropZoneContent = document.getElementById('dropZoneContent');
    const removeImgBtn = document.getElementById('removeImgBtn');
    const analyzeBtn = document.getElementById('analyzeBtn');
    const sampleChips = document.getElementById('sampleChips');

    const fileInfoBadge = document.getElementById('fileInfoBadge');
    const fileNameText = document.getElementById('fileNameText');
    const fileSizeText = document.getElementById('fileSizeText');
    const fileTypeText = document.getElementById('fileTypeText');

    const timingPanel = document.getElementById('timingPanel');
    const cnnTime = document.getElementById('cnnTime');
    const rnnTime = document.getElementById('rnnTime');
    const annTime = document.getElementById('annTime');
    const totalTime = document.getElementById('totalTime');

    const cnnBody = document.getElementById('cnnBody');
    const rnnBody = document.getElementById('rnnBody');
    const annBody = document.getElementById('annBody');

    const streamVideo = document.getElementById('streamVideo');
    const streamCategory = document.getElementById('streamCategory');
    const streamConfidence = document.getElementById('streamConfidence');
    const audioControlContainer = document.getElementById('audioControlContainer');
    const speakAudioBtn = document.getElementById('speakAudioBtn');
    const pauseAudioBtn = document.getElementById('pauseAudioBtn');
    const stopAudioBtn = document.getElementById('stopAudioBtn');
    const audioPlayText = document.getElementById('audioPlayText');
    const audioPauseText = document.getElementById('audioPauseText');

    let currentSelectedImage = null;
    let lastAnalysisData = null;
    let webcamStream = null;
    let streamTimer = null;

    fetchSystemStats();
    fetchDemoSamples();

    async function fetchSystemStats() {
        try {
            const res = await fetch('/api/stats');
            const data = await res.json();
            if (data.status === 'success') {
                const totalEl = document.getElementById('statTotalScans');
                const confEl = document.getElementById('statAvgConfidence');
                const latEl = document.getElementById('statAvgLatency');
                const todayEl = document.getElementById('statTodayScans');
                const badgeEl = document.getElementById('onnxEngineBadge');

                if (totalEl) totalEl.textContent = data.total_scans;
                if (confEl) confEl.textContent = data.total_scans > 0 ? `${data.avg_confidence}%` : 'N/A';
                if (todayEl) todayEl.textContent = data.today_scans;
                if (badgeEl) {
                    badgeEl.innerHTML = `<i class="fa-solid fa-microchip"></i> ${data.onnx_engine_name}`;
                }
            }
        } catch (err) {
            console.warn("Could not fetch system stats:", err);
        }
    }

    async function fetchDemoSamples() {
        try {
            const res = await fetch('/api/samples');
            const data = await res.json();
            if (data.status === 'success') {
                renderSampleChips(data.samples);
            }
        } catch (err) {
            console.error("Failed to load demo samples:", err);
        }
    }

    function renderSampleChips(samples) {
        if (!sampleChips) return;
        sampleChips.innerHTML = '';
        samples.forEach((sample, idx) => {
            const chip = document.createElement('div');
            chip.className = 'sample-chip';
            const sampleName = sample.title || sample.name || `Sample ${idx + 1}`;
            chip.innerHTML = `<i class="fa-solid fa-tag"></i> ${sampleName}`;
            chip.addEventListener('click', () => selectSample(sample, chip));
            sampleChips.appendChild(chip);
        });
    }

    function selectSample(sample, chipElement) {
        document.querySelectorAll('.sample-chip').forEach(c => c.classList.remove('active'));
        chipElement.classList.add('active');

        const imageUrl = sample.image_url || sample.url;
        currentSelectedImage = { type: 'url', data: imageUrl, name: sample.title || 'Sample Image', size: 'Remote Sample', mime: 'JPG' };
        imagePreview.src = imageUrl;
        
        dropZoneContent.classList.add('hidden');
        previewContainer.classList.remove('hidden');
        
        if (fileInfoBadge) {
            fileInfoBadge.classList.remove('hidden');
            fileNameText.textContent = `✓ ${currentSelectedImage.name}`;
            fileSizeText.textContent = currentSelectedImage.size;
            if (fileTypeText) fileTypeText.textContent = 'JPG';
        }

        analyzeBtn.disabled = false;
    }

    // Drag & Drop
    if (dropZone) {
        dropZone.addEventListener('dragover', (e) => {
            e.preventDefault();
            dropZone.classList.add('dragover');
        });

        dropZone.addEventListener('dragleave', () => {
            dropZone.classList.remove('dragover');
        });

        dropZone.addEventListener('drop', (e) => {
            e.preventDefault();
            dropZone.classList.remove('dragover');
            if (e.dataTransfer.files && e.dataTransfer.files.length > 0) {
                handleFileSelect(e.dataTransfer.files[0]);
            }
        });
    }

    if (fileInput) {
        fileInput.addEventListener('change', (e) => {
            if (e.target.files && e.target.files.length > 0) {
                handleFileSelect(e.target.files[0]);
            }
        });
    }

    function handleFileSelect(file) {
        const validTypes = ['image/png', 'image/jpeg', 'image/jpg', 'image/webp', 'image/bmp', 'image/gif', 'image/tiff'];
        const ext = file.name.split('.').pop().toLowerCase();
        const validExts = ['png', 'jpg', 'jpeg', 'webp', 'bmp', 'gif', 'tiff'];

        if (!validTypes.includes(file.type) && !validExts.includes(ext)) {
            alert('Unsupported image format. Please upload PNG, JPG, JPEG, or WEBP.');
            return;
        }

        if (file.size > 10 * 1024 * 1024) {
            alert('Image exceeds the maximum allowed file size (10 MB).');
            return;
        }

        const formattedSize = (file.size / (1024 * 1024)).toFixed(2) + ' MB';
        const fileExt = ext.toUpperCase() || 'IMAGE';
        currentSelectedImage = { type: 'file', data: file, name: file.name, size: formattedSize, mime: fileExt };

        const reader = new FileReader();
        reader.onload = (e) => {
            imagePreview.src = e.target.result;
            dropZoneContent.classList.add('hidden');
            previewContainer.classList.remove('hidden');

            if (fileInfoBadge) {
                fileInfoBadge.classList.remove('hidden');
                fileNameText.textContent = `✓ ${file.name}`;
                fileSizeText.textContent = formattedSize;
                if (fileTypeText) fileTypeText.textContent = fileExt;
            }

            analyzeBtn.disabled = false;
        };
        reader.onerror = () => {
            alert('The image could not be read. Please upload a valid image.');
        };
        reader.readAsDataURL(file);
    }

    if (removeImgBtn) {
        removeImgBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            currentSelectedImage = null;
            imagePreview.src = '';
            fileInput.value = '';
            previewContainer.classList.add('hidden');
            if (fileInfoBadge) fileInfoBadge.classList.add('hidden');
            dropZoneContent.classList.remove('hidden');
            analyzeBtn.disabled = true;
            document.querySelectorAll('.sample-chip').forEach(c => c.classList.remove('active'));
            resetRoiCanvas();
        });
    }

    // --- Interactive ROI Canvas Dragging ---
    const roiCanvas = document.getElementById('roiCanvas');
    const roiBanner = document.getElementById('roiBanner');
    const analyzeRoiBtn = document.getElementById('analyzeRoiBtn');
    const resetRoiBtn = document.getElementById('resetRoiBtn');
    let isDrawingRoi = false;
    let roiStartX = 0, roiStartY = 0, roiEndX = 0, roiEndY = 0;
    let selectedRoiBox = null;

    function initRoiCanvas() {
        if (!roiCanvas || !imagePreview) return;
        roiCanvas.width = imagePreview.clientWidth || 300;
        roiCanvas.height = imagePreview.clientHeight || 200;
    }

    imagePreview.addEventListener('load', initRoiCanvas);
    window.addEventListener('resize', initRoiCanvas);

    function resetRoiCanvas() {
        if (!roiCanvas) return;
        const ctx = roiCanvas.getContext('2d');
        ctx.clearRect(0, 0, roiCanvas.width, roiCanvas.height);
        selectedRoiBox = null;
        if (roiBanner) roiBanner.classList.add('hidden');
    }

    if (roiCanvas) {
        roiCanvas.addEventListener('mousedown', (e) => {
            const rect = roiCanvas.getBoundingClientRect();
            roiStartX = e.clientX - rect.left;
            roiStartY = e.clientY - rect.top;
            isDrawingRoi = true;
        });

        roiCanvas.addEventListener('mousemove', (e) => {
            if (!isDrawingRoi) return;
            const rect = roiCanvas.getBoundingClientRect();
            roiEndX = e.clientX - rect.left;
            roiEndY = e.clientY - rect.top;

            const ctx = roiCanvas.getContext('2d');
            ctx.clearRect(0, 0, roiCanvas.width, roiCanvas.height);

            const w = roiEndX - roiStartX;
            const h = roiEndY - roiStartY;

            ctx.strokeStyle = '#38bdf8';
            ctx.lineWidth = 2;
            ctx.setLineDash([6, 4]);
            ctx.strokeRect(roiStartX, roiStartY, w, h);

            ctx.fillStyle = 'rgba(56, 189, 248, 0.15)';
            ctx.fillRect(roiStartX, roiStartY, w, h);
        });

        roiCanvas.addEventListener('mouseup', () => {
            if (!isDrawingRoi) return;
            isDrawingRoi = false;

            const w = Math.abs(roiEndX - roiStartX);
            const h = Math.abs(roiEndY - roiStartY);

            if (w > 15 && h > 15) {
                const bx = Math.min(roiStartX, roiEndX);
                const by = Math.min(roiStartY, roiEndY);
                selectedRoiBox = { x: bx, y: by, width: w, height: h };
                if (roiBanner) roiBanner.classList.remove('hidden');
            } else {
                resetRoiCanvas();
            }
        });
    }

    if (resetRoiBtn) resetRoiBtn.addEventListener('click', resetRoiCanvas);

    if (analyzeRoiBtn) {
        analyzeRoiBtn.addEventListener('click', () => {
            if (!selectedRoiBox || !imagePreview.src) return;
            // Crop visual region using offscreen canvas
            const cropCanvas = document.createElement('canvas');
            const ctx = cropCanvas.getContext('2d');

            const scaleX = imagePreview.naturalWidth / roiCanvas.width;
            const scaleY = imagePreview.naturalHeight / roiCanvas.height;

            const cropX = selectedRoiBox.x * scaleX;
            const cropY = selectedRoiBox.y * scaleY;
            const cropW = selectedRoiBox.width * scaleX;
            const cropH = selectedRoiBox.height * scaleY;

            cropCanvas.width = cropW;
            cropCanvas.height = cropH;

            ctx.drawImage(imagePreview, cropX, cropY, cropW, cropH, 0, 0, cropW, cropH);

            const croppedDataUrl = cropCanvas.toDataURL('image/jpeg', 0.9);
            currentSelectedImage = { type: 'url', data: croppedDataUrl, name: 'Cropped ROI Region', size: 'ROI Crop', mime: 'JPG' };
            
            resetRoiCanvas();
            executePipeline();
        });
    }


    // Camera Stream
    window.startCameraStream = async function() {
        try {
            if (!webcamStream) {
                webcamStream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: "environment" } });
            }
            if (streamVideo) {
                streamVideo.srcObject = webcamStream;
            }
            if (streamTimer) clearInterval(streamTimer);
            streamTimer = setInterval(captureAndAnalyzeFrame, 1200);
        } catch (err) {
            console.warn("Camera stream notice:", err.message);
        }
    };

    window.stopCameraStream = function() {
        if (streamTimer) {
            clearInterval(streamTimer);
            streamTimer = null;
        }
        if (webcamStream) {
            webcamStream.getTracks().forEach(t => t.stop());
            webcamStream = null;
        }
    };

    async function captureAndAnalyzeFrame() {
        if (!streamVideo || !streamVideo.videoWidth) return;
        const canvas = document.createElement('canvas');
        const ctx = canvas.getContext('2d');
        canvas.width = 320;
        canvas.height = 240;
        ctx.drawImage(streamVideo, 0, 0, 320, 240);
        
        const frameB64 = canvas.toDataURL('image/jpeg', 0.7);
        try {
            const res = await fetch('/api/stream_analyze', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ frame: frameB64 })
            });
            const data = await res.json();
            if (data.status === 'success') {
                if (streamCategory) streamCategory.textContent = data.detected_category;
                if (streamConfidence) streamConfidence.textContent = `${data.confidence_score}%`;
            }
        } catch (err) {
            console.error("Stream analysis error:", err);
        }
    }

    window.captureStreamFrame = function() {
        if (!streamVideo || !streamVideo.videoWidth) return;
        const canvas = document.createElement('canvas');
        const ctx = canvas.getContext('2d');
        canvas.width = streamVideo.videoWidth || 640;
        canvas.height = streamVideo.videoHeight || 480;
        ctx.drawImage(streamVideo, 0, 0, canvas.width, canvas.height);
        
        const dataUrl = canvas.toDataURL('image/jpeg');
        imagePreview.src = dataUrl;
        currentSelectedImage = { type: 'url', data: dataUrl, name: 'Webcam Capture', size: 'Canvas Frame', mime: 'JPG' };
        
        dropZoneContent.classList.add('hidden');
        previewContainer.classList.remove('hidden');
        if (fileInfoBadge) {
            fileInfoBadge.classList.remove('hidden');
            fileNameText.textContent = `✓ Webcam Capture`;
            fileSizeText.textContent = 'Live Frame';
            if (fileTypeText) fileTypeText.textContent = 'JPG';
        }
        analyzeBtn.disabled = false;
        
        window.switchView('dashboardView');
        executePipeline();
    };

    // Database Scan History View Renderer
    window.fetchHistoryViewList = async function() {
        const container = document.getElementById('historyViewContent');
        if (!container) return;

        container.innerHTML = '<p style="color:var(--text-muted);"><i class="fa-solid fa-spinner fa-spin"></i> Querying SQLite database records...</p>';

        try {
            const res = await fetch('/api/history');
            const data = await res.json();
            if (data.status === 'success' && data.history && data.history.length > 0) {
                let html = `
                    <table class="history-table" style="width:100%; border-collapse:collapse; text-align:left;">
                        <thead>
                            <tr style="border-bottom:1px solid rgba(255,255,255,0.1); color:var(--text-muted); font-size:0.8rem; text-transform:uppercase;">
                                <th style="padding:10px;">Date/Time</th>
                                <th style="padding:10px;">User</th>
                                <th style="padding:10px;">Prediction</th>
                                <th style="padding:10px;">Prediction Confidence</th>
                                <th style="padding:10px;">Inference Time</th>
                                <th style="padding:10px;">Status</th>
                                <th style="padding:10px; text-align:right;">Actions</th>
                            </tr>
                        </thead>
                        <tbody>
                `;
                data.history.forEach(item => {
                    html += `
                        <tr style="border-bottom:1px solid rgba(255,255,255,0.05); font-size:0.88rem;">
                            <td style="padding:12px 10px; color:#e2e8f0; font-size:0.82rem;">${item.created_at}</td>
                            <td style="padding:12px 10px;"><span style="background:rgba(16, 185, 129, 0.15); color:#10b981; border:1px solid rgba(16, 185, 129, 0.3); padding:2px 8px; border-radius:6px; font-size:0.75rem;"><i class="fa-solid fa-user"></i> ${item.username || 'Anonymous'}</span></td>
                            <td style="padding:12px 10px; color:#38bdf8; font-weight:700;">${item.detected_category}</td>
                            <td style="padding:12px 10px; color:#10b981; font-weight:700;">${item.confidence}%</td>
                            <td style="padding:12px 10px; color:#a78bfa; font-weight:600;">Measured ms</td>
                            <td style="padding:12px 10px;"><span style="color:#10b981; font-size:0.75rem; background:rgba(16,185,129,0.1); padding:2px 6px; border-radius:4px;">● Processed</span></td>
                            <td style="padding:12px 10px; text-align:right;">
                                <a href="/api/export-csv" class="btn btn-outline btn-sm" style="padding:2px 8px; font-size:0.75rem;"><i class="fa-solid fa-download"></i> CSV</a>
                            </td>
                        </tr>
                    `;
                });
                html += `
                        </tbody>
                    </table>
                `;
                container.innerHTML = html;
            } else {
                container.innerHTML = '<p style="color:var(--text-muted); text-align:center; padding:30px;"><i class="fa-solid fa-folder-open" style="font-size:2rem; display:block; margin-bottom:8px;"></i> No analysis history records found in SQLite database.</p>';
            }
        } catch (err) {
            container.innerHTML = '<p style="color:#ef4444;">Failed to fetch history logs: ' + err.message + '</p>';
        }
    };

    let isAudioPaused = false;

    function resetAudioState() {
        window.speechSynthesis.cancel();
        isAudioPaused = false;
        if (audioPlayText) audioPlayText.textContent = 'Listen Audio';
        if (speakAudioBtn) {
            const icon = speakAudioBtn.querySelector('i');
            if (icon) icon.className = 'fa-solid fa-volume-high';
        }
        if (pauseAudioBtn) pauseAudioBtn.classList.add('hidden');
        if (stopAudioBtn) stopAudioBtn.classList.add('hidden');
        if (audioPauseText) audioPauseText.textContent = 'Pause';
        if (pauseAudioBtn) {
            const pIcon = pauseAudioBtn.querySelector('i');
            if (pIcon) pIcon.className = 'fa-solid fa-pause';
        }
    }

    if (speakAudioBtn) {
        speakAudioBtn.addEventListener('click', () => {
            if (!lastAnalysisData || !lastAnalysisData.rnn_stage) return;

            window.speechSynthesis.cancel();
            const textToSpeak = `${lastAnalysisData.cnn_stage.detected_category}. ${lastAnalysisData.rnn_stage.summary}. ${lastAnalysisData.rnn_stage.full_description}`;
            const utterance = new SpeechSynthesisUtterance(textToSpeak);

            utterance.onstart = () => {
                isAudioPaused = false;
                if (audioPlayText) audioPlayText.textContent = 'Replay';
                if (pauseAudioBtn) pauseAudioBtn.classList.remove('hidden');
                if (stopAudioBtn) stopAudioBtn.classList.remove('hidden');
                if (audioPauseText) audioPauseText.textContent = 'Pause';
                if (pauseAudioBtn) {
                    const pIcon = pauseAudioBtn.querySelector('i');
                    if (pIcon) pIcon.className = 'fa-solid fa-pause';
                }
            };

            utterance.onend = () => {
                resetAudioState();
            };

            utterance.onerror = () => {
                resetAudioState();
            };

            window.speechSynthesis.speak(utterance);
        });
    }

    if (pauseAudioBtn) {
        pauseAudioBtn.addEventListener('click', () => {
            if (!window.speechSynthesis.speaking) return;

            if (window.speechSynthesis.paused) {
                window.speechSynthesis.resume();
                isAudioPaused = false;
                if (audioPauseText) audioPauseText.textContent = 'Pause';
                if (pauseAudioBtn) {
                    const pIcon = pauseAudioBtn.querySelector('i');
                    if (pIcon) pIcon.className = 'fa-solid fa-pause';
                }
            } else {
                window.speechSynthesis.pause();
                isAudioPaused = true;
                if (audioPauseText) audioPauseText.textContent = 'Resume';
                if (pauseAudioBtn) {
                    const pIcon = pauseAudioBtn.querySelector('i');
                    if (pIcon) pIcon.className = 'fa-solid fa-play';
                }
            }
        });
    }

    if (stopAudioBtn) {
        stopAudioBtn.addEventListener('click', () => {
            resetAudioState();
        });
    }

    if (analyzeBtn) {
        analyzeBtn.addEventListener('click', executePipeline);
    }

    async function executePipeline() {
        if (!currentSelectedImage) return;

        dropZone.classList.add('scanning');
        analyzeBtn.disabled = true;
        analyzeBtn.innerHTML = '<i class="fa-solid fa-circle-notch fa-spin"></i> Uploading...';
        
        setTimeout(() => {
            if (analyzeBtn.disabled) analyzeBtn.innerHTML = '<i class="fa-solid fa-circle-notch fa-spin"></i> Analyzing image...';
        }, 300);

        setTimeout(() => {
            if (analyzeBtn.disabled) analyzeBtn.innerHTML = '<i class="fa-solid fa-circle-notch fa-spin"></i> Running CNN inference...';
        }, 700);

        cnnBody.innerHTML = '<div class="empty-state"><i class="fa-solid fa-circle-notch fa-spin"></i><p>Analyzing image & extracting visual features...</p></div>';
        rnnBody.innerHTML = '<div class="empty-state"><i class="fa-solid fa-circle-notch fa-spin"></i><p>Generating context analysis...</p></div>';
        annBody.innerHTML = '<div class="empty-state"><i class="fa-solid fa-circle-notch fa-spin"></i><p>Matching product recommendations...</p></div>';

        try {
            let response;
            if (currentSelectedImage.type === 'file') {
                const formData = new FormData();
                formData.append('image', currentSelectedImage.data);
                formData.append('top_k', 6);
                response = await fetch('/api/analyze', {
                    method: 'POST',
                    body: formData
                });
            } else {
                response = await fetch('/api/analyze', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ image_url: currentSelectedImage.data, top_k: 6 })
                });
            }

            const data = await response.json();
            dropZone.classList.remove('scanning');
            analyzeBtn.disabled = false;
            analyzeBtn.innerHTML = '<i class="fa-solid fa-bolt"></i> Analyze Image';

            if (data.status === 'success') {
                lastAnalysisData = data;
                if (audioControlContainer) audioControlContainer.classList.remove('hidden');
                if (speakAudioBtn) speakAudioBtn.classList.remove('hidden');
                fetchSystemStats();
                renderPipelineResults(data);
            } else {
                renderErrorState(data.message || 'Processing error');
            }

        } catch (err) {
            console.error("Pipeline error:", err);
            dropZone.classList.remove('scanning');
            analyzeBtn.disabled = false;
            analyzeBtn.innerHTML = '<i class="fa-solid fa-bolt"></i> Analyze Image';
            renderErrorState('Analysis could not be completed. Please try again.');
        }
    }

    function renderErrorState(msg) {
        cnnBody.innerHTML = `<div class="empty-state"><i class="fa-solid fa-triangle-exclamation" style="color: #ef4444;"></i><p>${msg}</p></div>`;
        rnnBody.innerHTML = `<div class="empty-state"><i class="fa-solid fa-triangle-exclamation" style="color: #ef4444;"></i><p>Context analysis unavailable.</p></div>`;
        annBody.innerHTML = `<div class="empty-state"><i class="fa-solid fa-triangle-exclamation" style="color: #ef4444;"></i><p>Product recommendations unavailable.</p></div>`;
    }

    function renderPipelineResults(data) {
        timingPanel.classList.remove('hidden');
        cnnTime.textContent = `${data.pipeline_timing.cnn_ms} ms`;
        rnnTime.textContent = `${data.pipeline_timing.rnn_ms} ms`;
        annTime.textContent = `${data.pipeline_timing.ann_ms} ms`;
        totalTime.textContent = `${data.pipeline_timing.total_ms} ms`;

        // STAGE 1: CNN Output & Grad-CAM Heatmap
        const cnn = data.cnn_stage;
        const embeddingDim = cnn.embedding_dim || 128;
        const vectorSample = cnn.visual_embedding_sample || [];
        const vectorHeights = vectorSample.map(v => Math.max(15, Math.min(100, Math.abs(v) * 100)));
        const barsHtml = vectorHeights.map(h => `<div class="v-bar" style="height: ${h}%"></div>`).join('');
        const vectorJsonStr = JSON.stringify(vectorSample);

        const originalSrc = imagePreview.src || '';
        const gradCamSrc = cnn.gradcam_heatmap || '';

        const dualViewHtml = gradCamSrc ? `
            <div style="margin-top: 14px;">
                <div style="font-size: 0.8rem; color: var(--text-muted); margin-bottom: 6px; display:flex; justify-content:space-between; align-items:center;">
                    <span><i class="fa-solid fa-fire-flame-curved" style="color:#f59e0b;"></i> VISUAL EXPLANATION</span>
                </div>
                <div class="gradcam-dual-view">
                    <div class="gradcam-box">
                        <small style="color:var(--text-muted); display:block; margin-bottom:4px;">Original Input</small>
                        <img src="${originalSrc}" alt="Original Input Image">
                    </div>
                    <div class="gradcam-box" style="border-color:rgba(245,158,11,0.4);">
                        <small style="color:#f59e0b; display:block; margin-bottom:4px;">Grad-CAM Heatmap</small>
                        <img src="${gradCamSrc}" alt="Grad-CAM Activation Heatmap">
                    </div>
                </div>
                <small style="color:var(--text-muted); display:block; margin-top:6px; font-size:0.75rem; text-align:center;">
                    Highlighted regions show the image areas that contributed most to the model's prediction.
                </small>
            </div>
        ` : '';

        cnnBody.innerHTML = `
            <div class="cnn-result-grid">
                <div class="category-highlight">
                    <div class="cat-label">Predicted Class</div>
                    <div class="cat-name">${cnn.detected_category}</div>
                    <div class="confidence-info" style="margin-top: 0.5rem;">
                        <small style="color: var(--text-muted);">Prediction Confidence: <strong>${cnn.confidence_score}%</strong> | Measured: <strong>${data.pipeline_timing.cnn_ms} ms</strong></small>
                        <div class="confidence-bar-bg" style="margin-top: 4px;">
                            <div class="confidence-bar-fill" style="width: ${cnn.confidence_score}%"></div>
                        </div>
                    </div>
                </div>

                <!-- Collapsible 128D Feature Vector -->
                <div class="feature-vector-visualizer" style="display:flex; flex-direction:column; justify-content:space-between;">
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
                        <div class="cat-label">${embeddingDim}D Visual Feature Vector</div>
                        <button class="btn btn-outline btn-sm" onclick="toggleVectorCollapse()" style="font-size:0.72rem; padding:2px 8px;">
                            <span id="vectorToggleText">View Feature Vector ▼</span>
                        </button>
                    </div>

                    <div id="vectorCollapseContainer" class="hidden" style="margin-top:8px; padding:10px; background:rgba(0,0,0,0.3); border-radius:6px; border:1px solid rgba(255,255,255,0.08);">
                        <div class="vector-bars" style="margin-bottom:8px;">${barsHtml}</div>
                        <div style="display:flex; justify-content:space-between; align-items:center;">
                            <span style="font-size:0.72rem; color:var(--text-muted);">Sample Float Values: [${vectorSample.slice(0, 4).join(', ')}...]</span>
                            <button class="btn btn-primary btn-sm" onclick="copyFeatureVector('${vectorJsonStr}')" style="font-size:0.72rem; padding:2px 8px;">
                                <i class="fa-solid fa-copy"></i> Copy Vector
                            </button>
                        </div>
                    </div>
                </div>
            </div>
            ${dualViewHtml}
        `;

        // STAGE 2: RNN Context Analysis
        const rnn = data.rnn_stage;
        const tagPills = (rnn.tags || []).map(t => `<span class="tag-pill"><i class="fa-solid fa-check"></i> ${t}</span>`).join('');

        rnnBody.innerHTML = `
            <div class="rnn-narrative-box">
                <div style="font-size:0.75rem; font-weight:700; color:var(--text-muted); text-transform:uppercase; margin-bottom:6px;">CONTEXT ANALYSIS</div>
                <div style="display:grid; grid-template-columns: repeat(4, 1fr); gap:8px; margin-bottom:12px; background:rgba(255,255,255,0.02); padding:10px; border-radius:6px; border:1px solid rgba(255,255,255,0.06);">
                    <div><small style="color:var(--text-muted); display:block;">Object</small><strong style="color:#fff; font-size:0.85rem;">${cnn.detected_category}</strong></div>
                    <div><small style="color:var(--text-muted); display:block;">Category</small><strong style="color:#38bdf8; font-size:0.85rem;">Visual Asset</strong></div>
                    <div><small style="color:var(--text-muted); display:block;">Scene</small><strong style="color:#a78bfa; font-size:0.85rem;">Studio Setting</strong></div>
                    <div><small style="color:var(--text-muted); display:block;">Context</small><strong style="color:#10b981; font-size:0.85rem;">Product Showcase</strong></div>
                </div>
                <div class="rnn-headline">${rnn.summary}</div>
                <div class="rnn-description" id="typewriterText"></div>
                <div class="tag-cloud" style="margin-top: 1rem;">${tagPills}</div>
            </div>
        `;

        const textEl = document.getElementById('typewriterText');
        let charIdx = 0;
        const fullText = rnn.full_description || 'Context analysis generated.';
        textEl.textContent = '';
        const timer = setInterval(() => {
            if (charIdx < fullText.length) {
                textEl.textContent += fullText.charAt(charIdx);
                charIdx++;
            } else {
                clearInterval(timer);
            }
        }, 12);

        // STAGE 3: ANN Recommendations
        const ann = data.ann_stage;
        const directList = ann.direct_matches || ann.products || [];
        const accessoryList = ann.related_accessories || [];

        function renderProductCards(items, tierTagText) {
            return items.map(p => {
                const livePrice = p.live_price ? `$${p.live_price}` : p.price;
                const stockStatus = p.live_stock_status || "In Stock";
                const buyUrl = p.live_buy_link || p.store_url || '#';
                const marketplace = p.marketplace || p.platform || 'Store';

                return `
                    <div class="product-card">
                        <div class="card-img-wrap">
                            <img src="${p.image_url}" alt="${p.title}" loading="lazy">
                            <span class="match-badge">${p.match_score}% Match</span>
                            <span class="tier-tag" style="position: absolute; top: 8px; left: 8px; background: rgba(0,0,0,0.75); color: #38bdf8; font-size: 0.7rem; padding: 2px 8px; border-radius: 12px; border: 1px solid rgba(56,189,248,0.4);">${tierTagText}</span>
                        </div>
                        <div class="product-details">
                            <span class="store-platform" style="display:inline-flex; align-items:center; gap:4px; font-size:0.75rem; color:#38bdf8;">
                                <i class="fa-solid fa-bag-shopping"></i> ${marketplace}
                            </span>
                            <h4 class="product-title" title="${p.title}">${p.title}</h4>
                            
                            <div style="margin:6px 0; display:flex; justify-content:space-between; align-items:center;">
                                <span class="tag-pill" style="font-size:0.68rem; padding:2px 6px; background:rgba(16,185,129,0.15); color:#10b981; border:1px solid rgba(16,185,129,0.3);">
                                    <i class="fa-solid fa-truck-fast"></i> ${stockStatus}
                                </span>
                                <button class="btn btn-outline btn-sm" onclick="addToCompare('${encodeURIComponent(JSON.stringify(p))}')" style="font-size:0.7rem; padding:2px 6px;" title="Compare item">
                                    <i class="fa-solid fa-plus"></i> Compare
                                </button>
                            </div>

                            <div class="product-meta" style="margin-top:8px;">
                                <span class="product-price">${livePrice}</span>
                                <a href="${buyUrl}" target="_blank" rel="noopener" class="btn-buy">
                                    Buy on ${marketplace} <i class="fa-solid fa-arrow-up-right-from-square"></i>
                                </a>
                            </div>
                        </div>
                    </div>
                `;
            }).join('');
        }


        let annHtml = '';
        if (directList.length > 0) {
            annHtml += `
                <div class="tier-section" style="margin-bottom: 1.5rem;">
                    <h4 style="font-size: 0.95rem; color: #38bdf8; margin-bottom: 0.75rem; display: flex; align-items: center; gap: 6px;">
                        <i class="fa-solid fa-bullseye"></i> Direct Category Matches (${cnn.detected_category})
                    </h4>
                    <div class="product-grid">${renderProductCards(directList, 'Direct Match')}</div>
                </div>
            `;
        }

        const tier2Title = ann.tier2_title || `Complementary Accessories for ${cnn.detected_category}`;

        if (accessoryList.length > 0) {
            annHtml += `
                <div class="tier-section">
                    <h4 style="font-size: 0.95rem; color: #a78bfa; margin-bottom: 0.75rem; display: flex; align-items: center; gap: 6px;">
                        <i class="fa-solid fa-plug-circle-bolt"></i> ${tier2Title}
                    </h4>
                    <div class="product-grid">${renderProductCards(accessoryList, 'Ecosystem Accessory')}</div>
                </div>
            `;
        }

        annBody.innerHTML = annHtml || '<div class="empty-state"><p>No product matches found in catalog.</p></div>';
    }
});
