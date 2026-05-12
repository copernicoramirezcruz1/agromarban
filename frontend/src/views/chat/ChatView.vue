<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <h1 class="text-3xl font-bold mb-8">Mensajes</h1>

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6 h-[600px]">
      <div class="card overflow-hidden flex flex-col">
        <div class="p-4 border-b border-gray-200">
          <input v-model="searchQuery" type="text" placeholder="Buscar conversaciones..." class="input-field text-sm" />
        </div>
        <div class="flex-1 overflow-y-auto">
          <div v-for="conv in filteredConversations" :key="conv.id" @click="selectConversation(conv)" class="p-4 border-b border-gray-100 cursor-pointer hover:bg-gray-50" :class="{ 'bg-primary-50': selectedConversation?.id === conv.id }">
            <div class="flex items-center gap-3">
              <div class="w-10 h-10 bg-primary-100 rounded-full flex items-center justify-center flex-shrink-0">
                <span class="text-primary-700 font-medium text-sm">{{ getInitials(conv) }}</span>
              </div>
              <div class="flex-1 min-w-0">
                <p class="font-medium truncate">{{ getOtherParticipant(conv) }}</p>
                <p class="text-sm text-gray-500 truncate">{{ conv.last_message?.content || 'Sin mensajes' }}</p>
              </div>
              <span v-if="conv.unread_count" class="bg-primary-600 text-white text-xs rounded-full w-5 h-5 flex items-center justify-center">
                {{ conv.unread_count }}
              </span>
            </div>
          </div>
        </div>
      </div>

      <div class="lg:col-span-2 card overflow-hidden flex flex-col">
        <div v-if="selectedConversation" class="flex flex-col h-full">
          <div class="p-4 border-b border-gray-200">
            <h3 class="font-semibold">{{ getOtherParticipant(selectedConversation) }}</h3>
          </div>

          <div ref="messagesContainer" class="flex-1 overflow-y-auto p-4 space-y-4">
            <div v-for="message in messages" :key="message.id" class="flex" :class="message.sender === authStore.user?.id ? 'justify-end' : 'justify-start'">
              <div class="max-w-[70%] rounded-2xl px-4 py-2" :class="message.sender === authStore.user?.id ? 'bg-primary-600 text-white' : 'bg-gray-100 text-gray-900'">
                <p>{{ message.content }}</p>
                <p class="text-xs mt-1" :class="message.sender === authStore.user?.id ? 'text-primary-200' : 'text-gray-500'">
                  {{ formatTime(message.created_at) }}
                </p>
              </div>
            </div>
          </div>

          <div class="p-4 border-t border-gray-200">
            <form @submit.prevent="sendMessage" class="flex gap-2">
              <input v-model="newMessage" type="text" placeholder="Escribe un mensaje..." class="input-field flex-1" />
              <button type="submit" class="btn-primary" :disabled="!newMessage.trim()">
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
                </svg>
              </button>
            </form>
          </div>
        </div>

        <div v-else class="flex-1 flex items-center justify-center text-gray-500">
          <div class="text-center">
            <svg class="w-16 h-16 mx-auto text-gray-300 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z" />
            </svg>
            <p>Selecciona una conversación</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, nextTick } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { chatService } from '@/services/endpoints'

const authStore = useAuthStore()
const conversations = ref([])
const selectedConversation = ref(null)
const messages = ref([])
const newMessage = ref('')
const searchQuery = ref('')
const messagesContainer = ref(null)

const filteredConversations = computed(() => {
  if (!searchQuery.value) return conversations.value
  return conversations.value.filter(conv => {
    const name = getOtherParticipant(conv).toLowerCase()
    return name.includes(searchQuery.value.toLowerCase())
  })
})

function getOtherParticipant(conv) {
  const other = conv.participants?.find(p => p.id !== authStore.user?.id)
  return other?.full_name || 'Usuario'
}

function getInitials(conv) {
  const name = getOtherParticipant(conv)
  return name.split(' ').map(n => n[0]).join('').toUpperCase().slice(0, 2)
}

function formatTime(date) {
  return new Date(date).toLocaleTimeString('es-BO', { hour: '2-digit', minute: '2-digit' })
}

async function selectConversation(conv) {
  selectedConversation.value = conv
  try {
    const { data } = await chatService.messages(conv.id)
    messages.value = data.results || data
    await chatService.markRead(conv.id)
    conv.unread_count = 0
    nextTick(() => scrollToBottom())
  } catch (error) {
    console.error('Error loading messages:', error)
  }
}

async function sendMessage() {
  if (!newMessage.value.trim() || !selectedConversation.value) return
  try {
    const { data } = await chatService.sendMessage(selectedConversation.value.id, {
      content: newMessage.value,
    })
    messages.value.push(data)
    newMessage.value = ''
    nextTick(() => scrollToBottom())
  } catch (error) {
    console.error('Error sending message:', error)
  }
}

function scrollToBottom() {
  if (messagesContainer.value) {
    messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
  }
}

onMounted(async () => {
  try {
    const { data } = await chatService.conversations()
    conversations.value = data.results || data
  } catch (error) {
    console.error('Error loading conversations:', error)
  }
})
</script>
