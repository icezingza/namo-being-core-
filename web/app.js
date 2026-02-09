// ===== Configuration =====
const SUPABASE_URL = 'https://bcytrcpeaknuelfmuiyx.supabase.co';
const SUPABASE_ANON_KEY = 'sb_publishable_veNve5MNuLNKswdvUXRDFg_LDYg4tjX';
const API_URL = 'http://localhost:8080';

// ===== Initialize Supabase =====
const sbClient = window.supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);

// ===== DOM Elements =====
const elements = {
    loginBtn: document.getElementById('login-btn'),
    logoutBtn: document.getElementById('logout-btn'),
    userInfo: document.getElementById('user-info'),
    userAvatar: document.getElementById('user-avatar'),
    userName: document.getElementById('user-name'),
    messagesContainer: document.getElementById('messages'),
    messageInput: document.getElementById('message-input'),
    sendBtn: document.getElementById('send-btn'),
    nreState: document.getElementById('nre-state'),
    loading: document.getElementById('loading')
};

// ===== State =====
let currentUser = null;
let nreState = 'AWAKENING';

// ===== Auth Functions =====
async function signInWithGitHub() {
    console.log('Attempting GitHub login...');
    showLoading(true);
    try {
        const { data, error } = await sbClient.auth.signInWithOAuth({
            provider: 'github',
            options: {
                redirectTo: 'http://localhost:5173/index.html'
            }
        });
        console.log('OAuth response:', { data, error });
        if (error) {
            console.error('Login error:', error);
            alert('Login Error: ' + error.message);
            showLoading(false);
        }
    } catch (e) {
        console.error('Exception:', e);
        alert('Exception: ' + e.message);
        showLoading(false);
    }
}

async function signOut() {
    showLoading(true);
    await sbClient.auth.signOut();
    currentUser = null;
    updateUI();
    showLoading(false);
}

function updateUI() {
    if (currentUser) {
        elements.loginBtn.classList.add('hidden');
        elements.userInfo.classList.remove('hidden');
        elements.userAvatar.src = currentUser.user_metadata?.avatar_url || '';
        elements.userName.textContent = currentUser.user_metadata?.user_name || 'User';
    } else {
        elements.loginBtn.classList.remove('hidden');
        elements.userInfo.classList.add('hidden');
    }
}

// ===== Chat Functions =====
async function sendMessage() {
    const message = elements.messageInput.value.trim();
    if (!message) return;

    // Add user message to UI
    addMessageToUI('user', message);
    elements.messageInput.value = '';
    elements.sendBtn.disabled = true;

    // Clear welcome message if exists
    const welcome = document.querySelector('.welcome-message');
    if (welcome) welcome.remove();

    try {
        // Send to API
        const response = await fetch(`${API_URL}/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                message: message,
                user_id: currentUser?.id || 'anonymous'
            })
        });

        if (!response.ok) throw new Error('API Error');

        const data = await response.json();

        // Update NRE state
        if (data.nre_state) {
            nreState = data.nre_state;
            elements.nreState.textContent = nreState;
        }

        // Add AI response
        addMessageToUI('ai', data.response);

    } catch (error) {
        console.error('Chat error:', error);
        addMessageToUI('ai', '⚠️ Connection error. Please make sure the API server is running.');
    }
}

function addMessageToUI(type, content) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${type}`;

    const avatar = type === 'ai' ? '🧠' : '👤';

    messageDiv.innerHTML = `
        <div class="message-avatar">${avatar}</div>
        <div class="message-content">${escapeHtml(content)}</div>
    `;

    elements.messagesContainer.appendChild(messageDiv);

    // Scroll to bottom
    elements.messagesContainer.scrollTop = elements.messagesContainer.scrollHeight;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML.replace(/\n/g, '<br>');
}

// ===== Input Handling =====
function handleInput() {
    const hasContent = elements.messageInput.value.trim().length > 0;
    elements.sendBtn.disabled = !hasContent;

    // Auto-resize textarea
    elements.messageInput.style.height = 'auto';
    elements.messageInput.style.height = Math.min(elements.messageInput.scrollHeight, 150) + 'px';
}

function handleKeyDown(e) {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
}

// ===== Utility Functions =====
function showLoading(show) {
    elements.loading.classList.toggle('hidden', !show);
}

// ===== Event Listeners =====
elements.loginBtn.addEventListener('click', signInWithGitHub);
elements.logoutBtn.addEventListener('click', signOut);
elements.sendBtn.addEventListener('click', sendMessage);
elements.messageInput.addEventListener('input', handleInput);
elements.messageInput.addEventListener('keydown', handleKeyDown);

// ===== Initialize =====
async function init() {
    // Check for existing session
    const { data: { session } } = await sbClient.auth.getSession();
    if (session) {
        currentUser = session.user;
    }

    // Listen for auth changes
    sbClient.auth.onAuthStateChange((event, session) => {
        currentUser = session?.user || null;
        updateUI();
    });

    updateUI();
}

init();
