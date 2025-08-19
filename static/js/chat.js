class ChatApp {
    constructor() {
        this.ws = null;
        this.clientId = this.generateClientId();
        this.isConnected = false;
        this.isTyping = false;
        this.lastActivity = Date.now();
        
        this.initializeElements();
        this.bindEvents();
        this.connectWebSocket();
        this.startActivityTracking();
    }
    
    generateClientId() {
        return 'client_' + Math.random().toString(36).substr(2, 9);
    }
    
    initializeElements() {
        this.chatMessages = document.getElementById('chatMessages');
        this.messageInput = document.getElementById('messageInput');
        this.sendBtn = document.getElementById('sendBtn');
        this.clearBtn = document.getElementById('clearBtn');
        this.summaryBtn = document.getElementById('summaryBtn');
        this.typingIndicator = document.getElementById('typingIndicator');
        this.summaryModal = document.getElementById('summaryModal');
        this.summaryContent = document.getElementById('summaryContent');
        this.closeModal = document.querySelector('.close');
        this.initiateBtn = document.getElementById('initiateBtn');
    }
    
    bindEvents() {
        // Send message events
        this.sendBtn.addEventListener('click', () => this.sendMessage());
        this.messageInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendMessage();
            }
        });
        
        // Auto-resize textarea
        this.messageInput.addEventListener('input', () => {
            this.messageInput.style.height = 'auto';
            this.messageInput.style.height = Math.min(this.messageInput.scrollHeight, 120) + 'px';
            this.updateActivity();
        });
        
        // Clear chat
        this.clearBtn.addEventListener('click', () => this.clearChat());
        
        // Summary modal
        this.summaryBtn.addEventListener('click', () => this.showSummary());
        this.closeModal.addEventListener('click', () => this.hideModal());
        
        // Proactive features
        if (this.initiateBtn) {
            this.initiateBtn.addEventListener('click', () => this.initiateConversation());
        }
        
        // Close modal when clicking outside
        window.addEventListener('click', (e) => {
            if (e.target === this.summaryModal) {
                this.hideModal();
            }
        });
    }
    
    connectWebSocket() {
        const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
        const wsUrl = `${protocol}//${window.location.host}/ws/${this.clientId}`;
        
        this.ws = new WebSocket(wsUrl);
        
        this.ws.onopen = () => {
            console.log('WebSocket connected');
            this.isConnected = true;
            this.updateConnectionStatus();
        };
        
        this.ws.onmessage = (event) => {
            const data = JSON.parse(event.data);
            this.handleWebSocketMessage(data);
        };
        
        this.ws.onclose = () => {
            console.log('WebSocket disconnected');
            this.isConnected = false;
            this.updateConnectionStatus();
            
            // Try to reconnect after 3 seconds
            setTimeout(() => {
                if (!this.isConnected) {
                    this.connectWebSocket();
                }
            }, 3000);
        };
        
        this.ws.onerror = (error) => {
            console.error('WebSocket error:', error);
            this.showSystemMessage('Connection error. Trying to reconnect...');
        };
    }
    
    handleWebSocketMessage(data) {
        switch (data.type) {
            case 'chunk':
                this.handleStreamingChunk(data.content);
                break;
            case 'complete':
                this.handleStreamingComplete(data.content);
                break;
            case 'status':
                this.showSystemMessage(data.content);
                break;
            case 'summary':
                this.displaySummary(data.content);
                break;
            case 'proactive':
                this.handleProactiveMessage(data.content);
                break;
            case 'error':
                this.showSystemMessage(`Error: ${data.content}`, 'error');
                break;
        }
    }
    
    sendMessage() {
        const message = this.messageInput.value.trim();
        if (!message || !this.isConnected) return;
        
        // Add user message to chat
        this.addMessage('user', message);
        
        // Clear input and reset height
        this.messageInput.value = '';
        this.messageInput.style.height = 'auto';
        
        // Disable input while processing
        this.setInputState(false);
        
        // Send message via WebSocket
        this.ws.send(JSON.stringify({
            type: 'message',
            content: message
        }));
        
        // Start typing indicator
        this.startTyping();
    }
    
    handleStreamingChunk(content) {
        if (!this.isTyping) {
            this.startTyping();
        }
        
        // Add or update assistant message
        let assistantMessage = this.chatMessages.querySelector('.message.assistant:last-child');
        if (!assistantMessage) {
            assistantMessage = this.createMessageElement('assistant');
            this.chatMessages.appendChild(assistantMessage);
        }
        
        const messageContent = assistantMessage.querySelector('.message-content');
        messageContent.textContent += content;
        
        // Scroll to bottom
        this.scrollToBottom();
    }
    
    handleStreamingComplete(fullContent) {
        this.stopTyping();
        this.setInputState(true);
        
        // Update the final message
        let assistantMessage = this.chatMessages.querySelector('.message.assistant:last-child');
        if (assistantMessage) {
            const messageContent = assistantMessage.querySelector('.message-content');
            messageContent.textContent = fullContent;
        }
        
        this.scrollToBottom();
    }
    
    startTyping() {
        this.isTyping = true;
        this.typingIndicator.style.display = 'flex';
    }
    
    stopTyping() {
        this.isTyping = false;
        this.typingIndicator.style.display = 'none';
    }
    
    addMessage(role, content) {
        const messageElement = this.createMessageElement(role, content);
        this.chatMessages.appendChild(messageElement);
        this.scrollToBottom();
    }
    
    createMessageElement(role, content = '') {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${role}`;
        
        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        contentDiv.textContent = content;
        
        messageDiv.appendChild(contentDiv);
        return messageDiv;
    }
    
    showSystemMessage(content, type = 'info') {
        const messageElement = this.createMessageElement('system');
        const contentDiv = messageElement.querySelector('.message-content');
        
        if (type === 'error') {
            contentDiv.style.background = '#ffebee';
            contentDiv.style.color = '#c62828';
        }
        
        contentDiv.innerHTML = `<i class="fas fa-${type === 'error' ? 'exclamation-triangle' : 'info-circle'}"></i> ${content}`;
        
        this.chatMessages.appendChild(messageElement);
        this.scrollToBottom();
        
        // Auto-remove system messages after 5 seconds
        setTimeout(() => {
            if (messageElement.parentNode) {
                messageElement.remove();
            }
        }, 5000);
    }
    
    clearChat() {
        if (confirm('Are you sure you want to clear the chat history?')) {
            this.chatMessages.innerHTML = `
                <div class="message system">
                    <div class="message-content">
                        <i class="fas fa-info-circle"></i>
                        Chat history cleared. How can I help you?
                    </div>
                </div>
            `;
            
            if (this.isConnected) {
                this.ws.send(JSON.stringify({ type: 'clear' }));
            }
        }
    }
    
    showSummary() {
        if (this.isConnected) {
            this.ws.send(JSON.stringify({ type: 'summary' }));
        } else {
            this.showSystemMessage('Not connected to server', 'error');
        }
    }
    
    displaySummary(summary) {
        const content = `
            <div class="summary-stats">
                <h3>Conversation Statistics</h3>
                <p><strong>Total Messages:</strong> ${summary.message_count}</p>
                <p><strong>User Messages:</strong> ${summary.user_messages}</p>
                <p><strong>Assistant Messages:</strong> ${summary.assistant_messages}</p>
            </div>
            <div class="conversation-history">
                <h3>Message History</h3>
                <div class="history-list">
                    ${summary.history.map((msg, index) => `
                        <div class="history-item ${msg.role}">
                            <strong>${msg.role === 'user' ? 'You' : 'AI'}:</strong>
                            <span>${msg.content.substring(0, 100)}${msg.content.length > 100 ? '...' : ''}</span>
                        </div>
                    `).join('')}
                </div>
            </div>
        `;
        
        this.summaryContent.innerHTML = content;
        this.summaryModal.style.display = 'block';
    }
    
    hideModal() {
        this.summaryModal.style.display = 'none';
    }
    
    setInputState(enabled) {
        this.messageInput.disabled = !enabled;
        this.sendBtn.disabled = !enabled;
        
        if (enabled) {
            this.messageInput.focus();
        }
    }
    
    updateConnectionStatus() {
        const status = this.isConnected ? 'Connected' : 'Disconnected';
        const color = this.isConnected ? '#4CAF50' : '#f44336';
        
        // Update header with connection status
        const header = document.querySelector('.chat-header h1');
        header.innerHTML = `<i class="fas fa-robot"></i> AI Chat Agent <span style="font-size: 0.8rem; color: ${color};">(${status})</span>`;
    }
    
    scrollToBottom() {
        this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
    }
    
    initiateConversation() {
        if (this.isConnected) {
            this.ws.send(JSON.stringify({ type: 'initiate' }));
        } else {
            this.showSystemMessage('Not connected to server', 'error');
        }
    }
    
    handleProactiveMessage(content) {
        // Add proactive message as assistant message
        const messageElement = this.createMessageElement('assistant', content);
        messageElement.classList.add('proactive');
        this.chatMessages.appendChild(messageElement);
        this.scrollToBottom();
    }
    
    updateUserProfile(key, value) {
        if (this.isConnected) {
            this.ws.send(JSON.stringify({
                type: 'update_profile',
                key: key,
                value: value
            }));
        }
    }
    
    updateActivity() {
        this.lastActivity = Date.now();
    }
    
    startActivityTracking() {
        // Track user activity
        const activityEvents = ['mousedown', 'mousemove', 'keypress', 'scroll', 'touchstart'];
        activityEvents.forEach(event => {
            document.addEventListener(event, () => this.updateActivity(), { passive: true });
        });
    }
}

// Initialize the chat app when the page loads
document.addEventListener('DOMContentLoaded', () => {
    new ChatApp();
});
