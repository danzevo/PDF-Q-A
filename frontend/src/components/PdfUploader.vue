<template>
    <div class="bg-gray-800 p-6 rounded-lg shadow-xl mb-8 mx-auto w-full max-w-2xl border border-gray-700">
        <h2 class="text-xl font-semibold mb-4 text-gray-300">1. Upload Knowledge</h2>
        <div class="flex gap-4 items-center">
            <input type="file" @change="handleFileUpload" 
                class="block w-full text-sm text-gray-400 file:mr-4 file:py-2 file:px-4 file:rounded-md file:border-0 file:text-sm file:font-semibold file:bg-blue-600 file:text-white hover:file:bg-blue-500 cursor-pointer">
            <button @click="uploadPdf" :disabled="isUploading"
                class="bg-blue-600 hover:bg-blue-500 px-6 py-2 rounded-md font-bold transition disabled:opacity-50">
                {{ isUploading ? 'Uploading...' : 'Process PDF' }}
            </button>    
        </div>
        <p v-if="uploadMessage" class="text-green-400 mt-4 text-sm">{{ uploadMessage }}</p>
    </div>
</template>
<script setup>
import { ref } from 'vue'

const selectedFile = ref(null)
const uploadMessage = ref('')
const isUploading = ref(false)

const props = defineProps({
    myNamespace: String
})

const handleFileUpload = (event) => {
    selectedFile.value = event.target.files[0]
    uploadMessage.value = ''
}

const uploadPdf = async() => {
    if(!selectedFile.value) return alert("Please select a file first!")
    if (selectedFile.value.type !== 'application/pdf') {
        return alert("Only PDF files are allowed!")
    }

    isUploading.value = true
    const formData = new FormData()
    formData.append("file", selectedFile.value)
    formData.append("namespace", props.myNamespace)

    try {
        const response = await fetch("http://localhost:8000/upload", 
        { method: "POST", body: formData })

        const data = await response.json()
        if(data.error) throw new Error(data.error)

        uploadMessage.value = data.message
    } catch (error) {
        alert("Error: "+error.message)
    } finally {
        isUploading.value = false
    }

}
</script>