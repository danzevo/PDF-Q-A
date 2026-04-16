<script setup>
import { onMounted, ref } from 'vue';
import ChatBox from './components/ChatBox.vue';
import PdfUploader from './components/PdfUploader.vue';

const globalNamespace = ref('Alice')

onMounted(() => {
  let sessionId = localStorage.getItem('pdf_qa_session')

  if(!sessionId) {
    sessionId = crypto.randomUUID()

    localStorage.setItem('pdf_qa_session', sessionId)
    globalNamespace.value = sessionId
  }
})

const wipeMemory = async () => {
  if(!confirm(`Are you sure you want to delete all AI memory for user '${globalNamespace.value}'?`)) return;

  const formData = new FormData()
  formData.append('namespace', globalNamespace.value)

  try {
    const response = await fetch("http://localhost:8000/wipe", {
      method: "DELETE",
      body: formData
    })

    const data = await response.json()
    if(data.error) throw new Error(data.error)

    alert("🗑️ Memory completely wiped! You can now start fresh.")
  } catch (error) {
    alert("Error wiping memory: "+error.message)
  }
}
</script>

<template>
  <div class="min-h-screen bg-gray-900 text-white flex flex-col p-8">
    <h1 class="text-4xl font-bold text-center mb-8 text-blue-400">
      🧠 Local PDF Q&A
    </h1>

    <div class="mx-auto w-full max-w-2xl flex justify-center items-center gap-4 mb-8 bg-gray-800 p-4 rounded-lg shadow-xl border border-gray-700">
      <div>
        <label class="font-semibold text-gray-300 mr-4">Current User Namespace:</label>
        <input v-model="globalNamespace"
              type="text"
              readonly
              class="bg-gray-900 border border-gray-600 rounded-md px-4 py-2 text-gray-500 cursor-not-allowed w-80">
      </div>
      <button @click="wipeMemory"
              class="bg-red-600 hover:bg-red-500 px-4 py-2 rounded-md font-bold transition flex items-center">
        🗑️ Clear Memory
      </button>
    </div>
    <PdfUploader :myNamespace="globalNamespace"/>
    <ChatBox :myNamespace="globalNamespace"/>
  </div>>
</template>
