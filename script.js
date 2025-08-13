
// Function to toggle between login and dashboard pages
function showDashboard() {
    document.getElementById('loginPage').style.display = 'none';
    document.getElementById('dashboardPage').style.display = 'block';
}

// Chatbot functionality
function toggleChat() {
    const chatPopup = document.getElementById('chatPopup');
    if (chatPopup.style.display === 'none' || chatPopup.style.display === '') {
        chatPopup.style.display = 'flex';
    } else {
        chatPopup.style.display = 'none';
    }
}

async function sendMessage() {
    const chatInput = document.getElementById('chatInput');
    const chatMessages = document.getElementById('chatMessages');

    if (chatInput.value.trim() === '') return;

    // ✅ Add user message
    const userMessage = document.createElement('div');
    userMessage.className = 'message user';
    userMessage.textContent = chatInput.value;
    chatMessages.appendChild(userMessage);

    // ✅ Send request to Flask API
    const userText = chatInput.value;
    chatInput.value = '';

    try {
        const response = await fetch('http://127.0.0.1:5000/sendMessage', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                message: userText
            })
        });

        const data = await response.json();

        if (data.error) {
            throw new Error(data.error);
        }

        // ✅ Display bot response
        const botMessage = document.createElement('div');
        botMessage.className = 'message bot';
        botMessage.textContent = data.response;
        chatMessages.appendChild(botMessage);

    } catch (error) {
        console.error('Error:', error);

        // ✅ Show Error Message
        const errorMessage = document.createElement('div');
        errorMessage.className = 'message bot';
        errorMessage.textContent = '⚠️ Sorry, I am unable to respond right now.';
        chatMessages.appendChild(errorMessage);
    }

    // ✅ Scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}



// Initialize the app
document.addEventListener('DOMContentLoaded', () => {
    document.getElementById('dashboardPage').style.display = 'none';
    document.getElementById('chatPopup').style.display = 'none';
});