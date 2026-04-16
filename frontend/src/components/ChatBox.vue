<template>
    <div class="bg-gray-800 p-6 rounded-lg shadow-xl mx-auto w-full max-w-2xl border border-gray-700 flex-grow flex flex-col h-[500px]">
        <h2 class="text-xl font-semibold mb-4 text-gray-300">2. Chat with Document</h2>
        <div class="flex-grow bg-gray-900 p-4 rounded-md border border-gray-700 mb-4 overflow-y-auto flex flex-col gap-3">
            <div v-for="(msg, index) in chatHistory" :key="index" class="flex" :class="msg.isUser ? 'justify-end' : 'justify-start'">
                <span class="inline-block p-3 rounded-lg max-w-[80%] whitespace-pre-line"
                    :class="msg.isUser ? 'bg-blue-600 text-white rounded-br-none' : 'bg-gray-700 text-gray-200 rounded-bl-none'">
                    {{ msg.text }}
                </span>
            </div>
            <div v-if="chatHistory.length === 0" class="text-gray-500 text-center mt-10 italic">
                No message yet. Send a question below!
            </div>
        </div>
        <div class="flex gap-2">
            <input v-model="question"
                @keyup.enter="askQuestion"
                type="text"
                placeholder="Ask a question about the PDF..."
                class="flex-grow bg-gray-900 border border-gray-700 rounded-md px-4 py-3 text-white focus:outline-none focus:border-blue-500 transition">
            <button
                @click="askQuestion"
                :disabled="isAsking"
                class="bg-green-600 hover:bg-green-500 px-8 py-3 rounded-md font-bold transition disabled:opacity-50">
                {{ isAsking ? 'Thinking...' : 'Ask ✨' }}
            </button>
        </div>
    </div>
</template>

<script setup>
import { ref } from 'vue';

const question = ref('')
const isAsking = ref(false)
const chatHistory = ref([])

const props = defineProps({
    myNamespace: String
})

const askQuestion = async () => {
    if(!question.value.trim()) return
    if(isAsking.value) return

    chatHistory.value.push({ text: question.value, isUser: true })
    const currentQuestion = question.value
    question.value = ''
    isAsking.value = true

    const formData = new FormData()
    formData.append('question', currentQuestion)
    formData.append("namespace", props.myNamespace)

    try {
        const response = await fetch('http://localhost:8000/ask',
            { method: "POST", body: formData }
        )

        const data = await response.json()
        if(data.error) throw new Error(data.error)

        chatHistory.value.push({ text: data.answer, isUser: false })
    } catch (error) {
        chatHistory.value.push({ text: "Error: "+ error.message, isUser: false })
    } finally {
        isAsking.value = false
    }
}
</script>