(() => {
	const wsUrl = () => {
		const host = location.hostname || 'localhost';
		const proto = location.protocol === 'https:' ? 'wss' : 'ws';
		const params = new URLSearchParams(location.search);
		const port = params.get('wsPort') || '8000';
		return `${proto}://${host}:${port}/ws`;
	};

	let ws = null;
	let recognizing = false;
	let recognition = null;
	const captionsEl = document.getElementById('captions');
	const startBtn = document.getElementById('startBtn');
	const stopBtn = document.getElementById('stopBtn');
	const targetLang = document.getElementById('targetLang');
	const simplify = document.getElementById('simplify');
	const readingLevel = document.getElementById('readingLevel');
	const highContrast = document.getElementById('highContrast');
	const fontSize = document.getElementById('fontSize');

	function setContrast() {
		captionsEl.classList.toggle('high-contrast', highContrast.checked);
	}

	function setFontSize() {
		captionsEl.style.fontSize = `${fontSize.value}px`;
	}

	function connectWS() {
		ws = new WebSocket(wsUrl());
		ws.onopen = () => {};
		ws.onmessage = (evt) => {
			try {
				const data = JSON.parse(evt.data);
				if (data.type && data.captions) {
					renderCaption(data);
				}
			} catch {}
		};
		ws.onclose = () => { ws = null; };
	}

	function renderCaption(payload) {
		const selected = targetLang.value;
		const text = payload.captions[selected] ?? payload.simplified;
		const p = document.createElement('div');
		p.textContent = text;
		p.className = payload.type === 'final' ? 'final' : 'interim';
		if (payload.type === 'final') {
			// remove previous interim lines to keep view clean
			[...captionsEl.querySelectorAll('.interim')].forEach(el => el.remove());
		}
		captionsEl.appendChild(p);
		captionsEl.scrollTop = captionsEl.scrollHeight;
	}

	function sendTranscript(type, text) {
		if (!ws || ws.readyState !== 1) return;
		const msg = {
			type,
			text,
			source_lang: navigator.language || 'en-IN',
			targets: [targetLang.value],
			simplify: simplify.checked,
			reading_level: readingLevel.value,
		};
		ws.send(JSON.stringify(msg));
	}

	function startRecognition() {
		const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
		if (!SR) {
			alert('Speech Recognition not supported in this browser. Use Chrome on desktop.');
			return;
		}
		recognition = new SR();
		recognition.lang = (navigator.language || 'en-IN');
		recognition.continuous = true;
		recognition.interimResults = true;
		recognition.onresult = (event) => {
			let interim = '';
			let finalText = '';
			for (let i = event.resultIndex; i < event.results.length; i++) {
				const res = event.results[i];
				if (res.isFinal) finalText += res[0].transcript;
				else interim += res[0].transcript;
			}
			if (interim) sendTranscript('interim', interim);
			if (finalText) sendTranscript('final', finalText);
		};
		recognition.onerror = () => {};
		recognition.onend = () => {
			if (recognizing) {
				recognition.start();
			}
		};
		recognition.start();
		recognizing = true;
		startBtn.disabled = true;
		stopBtn.disabled = false;
	}

	function stopRecognition() {
		if (recognition) {
			recognition.stop();
			recognition = null;
		}
		recognizing = false;
		startBtn.disabled = false;
		stopBtn.disabled = true;
	}

	startBtn.addEventListener('click', () => {
		if (!ws) connectWS();
		startRecognition();
	});
	stopBtn.addEventListener('click', () => {
		stopRecognition();
		if (ws) { ws.close(); ws = null; }
	});
	fontSize.addEventListener('input', setFontSize);
	highContrast.addEventListener('change', setContrast);

	setFontSize();
	setContrast();
})();


