async function sendQuestion() {
    const questionInput = document.getElementById("questionInput");
    const question = questionInput.value.trim();
    const chatBox = document.getElementById("chatBox");

    if (!question) {
        alert("الرجاء كتابة سؤال");
        return;
    }

    // عرض رسالة المستخدم
    const userMessage = document.createElement("div");
    userMessage.className = "message user-message";
    userMessage.innerHTML = `<strong>أنت:</strong><p>${question}</p>`;
    chatBox.appendChild(userMessage);

    questionInput.value = "";

    // رسالة انتظار
    const loadingMessage = document.createElement("div");
    loadingMessage.className = "message bot-message";
    loadingMessage.innerHTML = `<strong>المساعد:</strong><p>جارٍ التفكير...</p>`;
    chatBox.appendChild(loadingMessage);

    chatBox.scrollTop = chatBox.scrollHeight;

    try {
        const response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question: question })
        });

        const data = await response.json();

        loadingMessage.remove();

        const botMessage = document.createElement("div");
        botMessage.className = "message bot-message";

        if (response.ok && data.answer) {
            botMessage.innerHTML = `<strong>المساعد:</strong><p>${data.answer}</p>`;
        } else {
            botMessage.innerHTML = `<strong>المساعد:</strong><p>خطأ: ${data.error || "فشل غير معروف"}</p>`;
            console.error("API Error:", data);
        }

        chatBox.appendChild(botMessage);
        chatBox.scrollTop = chatBox.scrollHeight;

    } catch (error) {
        loadingMessage.remove();

        const errorMessage = document.createElement("div");
        errorMessage.className = "message bot-message";
        errorMessage.innerHTML = `<strong>المساعد:</strong><p>تعذر الاتصال بالخادم: ${error.message}</p>`;
        chatBox.appendChild(errorMessage);

        console.error("Fetch Error:", error);
        chatBox.scrollTop = chatBox.scrollHeight;
    }
}

async function clearChat() {
    const confirmClear = confirm("هل تريد مسح المحادثة؟");
    if (!confirmClear) return;

    try {
        const response = await fetch("/clear-chat", {
            method: "POST"
        });

        const data = await response.json();

        if (data.message) {
            document.getElementById("chatBox").innerHTML = "";
        }
    } catch (error) {
        alert("حدث خطأ أثناء مسح المحادثة");
    }
}