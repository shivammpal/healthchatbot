import { useState, useRef, useEffect } from 'react'
import { Send, Bot, User, Sparkles, Loader2, Info } from 'lucide-react'

function App() {
  const [messages, setMessages] = useState([
    { 
      sender: 'bot', 
      text: "Hello. I'm your wellness companion. I'm here to listen, support, and help you find clarity. How are you feeling right now?" 
    }
  ])
  const [input, setInput] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [sessionId, setSessionId] = useState(null)
  const messagesEndRef = useRef(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" })
  }
  useEffect(scrollToBottom, [messages])

  const sendMessage = async () => {
    if (!input.trim()) return

    const userMessage = { sender: 'user', text: input }
    setMessages((prev) => [...prev, userMessage])
    setInput('')
    setIsLoading(true)

    try {
      const response = await fetch('http://127.0.0.1:8000/api/v1/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ 
          message: userMessage.text,
          session_id: sessionId 
        })
      })

      const data = await response.json()
      if (data.session_id) setSessionId(data.session_id)

      setMessages((prev) => [...prev, { sender: 'bot', text: data.bot_response }])

    } catch (error) {
      console.error("Error:", error)
      setMessages((prev) => [...prev, { sender: 'bot', text: "I'm having trouble reaching the server right now." }])
    } finally {
      setIsLoading(false)
    }
  }

  return (
    // CHANGE 1: Stronger Gradient Background (Teal to Blue)
    <div className="min-h-screen bg-gradient-to-br from-teal-100 via-blue-100 to-indigo-100 flex items-center justify-center p-4 sm:p-6 font-sans">
      
      {/* Main Container - Added stronger shadow for 'pop' */}
      <div className="w-full max-w-4xl bg-white rounded-3xl shadow-2xl overflow-hidden flex flex-col h-[85vh] ring-1 ring-black/5">
        
        {/* CHANGE 2: Header now has a soft color background */}
        <div className="bg-slate-50 p-4 sm:p-6 border-b border-slate-100 flex items-center justify-between sticky top-0 z-10">
          <div className="flex items-center gap-4">
            <div className="bg-teal-600 p-2.5 rounded-xl shadow-lg shadow-teal-200">
              <Bot className="w-6 h-6 text-white" />
            </div>
            <div>
              <h1 className="text-xl font-bold text-slate-800 flex items-center gap-2">
                Mindful AI
                <Sparkles className="w-4 h-4 text-teal-500" />
              </h1>
              <p className="text-xs text-slate-500 font-medium tracking-wide uppercase">Your private space</p>
            </div>
          </div>
          <button className="text-slate-400 hover:text-teal-600 transition-colors p-2 hover:bg-slate-100 rounded-full">
            <Info className="w-5 h-5" />
          </button>
        </div>

        {/* Chat Area - Subtle pattern background */}
        <div className="flex-1 overflow-y-auto p-4 sm:p-6 space-y-6 bg-slate-50">
          {messages.map((msg, index) => (
            <div 
              key={index} 
              className={`flex gap-4 animate-fade-in ${msg.sender === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              {/* Bot Avatar */}
              {msg.sender === 'bot' && (
                <div className="w-9 h-9 rounded-full bg-white flex items-center justify-center flex-shrink-0 border border-slate-200 shadow-sm">
                  <Bot className="w-5 h-5 text-teal-600" />
                </div>
              )}

              {/* CHANGE 3: Higher Contrast Bubbles */}
              <div className={`max-w-[80%] sm:max-w-[70%] p-5 rounded-2xl shadow-sm text-[15px] leading-relaxed ${
                msg.sender === 'user' 
                  ? 'bg-teal-600 text-white rounded-br-none shadow-teal-200' 
                  : 'bg-white text-slate-700 border border-slate-100 rounded-bl-none shadow-sm'
              }`}>
                <p className="whitespace-pre-wrap">{msg.text}</p>
              </div>

              {/* User Avatar */}
              {msg.sender === 'user' && (
                <div className="w-9 h-9 rounded-full bg-indigo-100 flex items-center justify-center flex-shrink-0 border border-indigo-200">
                  <User className="w-5 h-5 text-indigo-600" />
                </div>
              )}
            </div>
          ))}

          {/* Typing Indicator */}
          {isLoading && (
            <div className="flex gap-4 animate-fade-in">
               <div className="w-9 h-9 rounded-full bg-white flex items-center justify-center border border-slate-200 shadow-sm">
                <Loader2 className="w-5 h-5 text-teal-600 animate-spin" />
              </div>
              <div className="bg-white px-4 py-4 rounded-2xl rounded-bl-none border border-slate-100 shadow-sm flex items-center gap-1.5">
                <span className="w-2 h-2 bg-slate-400 rounded-full animate-bounce" style={{ animationDelay: '0ms' }}></span>
                <span className="w-2 h-2 bg-slate-400 rounded-full animate-bounce" style={{ animationDelay: '150ms' }}></span>
                <span className="w-2 h-2 bg-slate-400 rounded-full animate-bounce" style={{ animationDelay: '300ms' }}></span>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        {/* Input Area */}
        <div className="p-4 sm:p-6 bg-white border-t border-slate-100">
          <div className="relative flex items-center">
            <input
              type="text"
              className="w-full bg-slate-50 border border-slate-200 text-slate-800 text-sm rounded-full pl-6 pr-14 py-4 focus:outline-none focus:ring-2 focus:ring-teal-500/20 focus:border-teal-500 transition-all shadow-inner"
              placeholder="Type a message..."
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && sendMessage()}
              disabled={isLoading}
            />
            <button
              onClick={sendMessage}
              disabled={isLoading || !input.trim()}
              className="absolute right-2 p-2.5 bg-teal-600 hover:bg-teal-700 text-white rounded-full transition-all disabled:opacity-50 disabled:hover:bg-teal-600 shadow-md hover:shadow-lg"
            >
              <Send className="w-5 h-5 pl-0.5" />
            </button>
          </div>
          <p className="text-center text-[11px] text-slate-400 mt-3 font-medium">
             AI responses. For emergencies, call <span className="text-red-500 font-bold">988</span>.
          </p>
        </div>
      </div>
    </div>
  )
}

export default App