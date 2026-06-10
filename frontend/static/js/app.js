const chatWindow = document.getElementById('chatWindow');
const userInput = document.getElementById('userInput');
const sendBtn = document.getElementById('sendBtn');

let history = [];

function addMessage(role, text, isTyping = false) {
    const div = document.createElement('div');
    div.classList.add('message', role);
    if (isTyping) div.classList.add('typing');
    div.innerHTML = `<div class="bubble">${text}</div>`;
    chatWindow.appendChild(div);
    chatWindow.scrollTop = chatWindow.scrollHeight;
    return div;
}

function setLoading(loading) {
    sendBtn.disabled = loading;
    userInput.disabled = loading;
}

async function sendMessage() {
    const message = userInput.value.trim();
    if (!message) return;

    addMessage('user', message);
    userInput.value = '';

    const typingDiv = addMessage('assistant', 'Aen is typing...', true);

    setLoading(true);

    try {
        const res = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message, history })
        });

        const data = await res.json();

        typingDiv.remove();
        addMessage('assistant', data.response);

        history.push({ role: 'user', content: message });
        history.push({ role: 'assistant', content: data.response });

    } catch (error) {
        typingDiv.remove();
        addMessage('assistant', 'Something went wrong. Please try again.');
    }

    setLoading(false);
}

sendBtn.addEventListener('click', sendMessage);

userInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});