import axios from 'axios';
import { useState, keydown} from 'react';

function App() {
  const [input, setInput] = useState('');
  const fetchFromAPI = async () => { 
    try{ 
      const response = await axios.get('http://localhost:8081/chat')
      console.log(response.data)
    }catch (error) {
      console.error('Error fetching from API:', error)
    }
  }

  const [messages, setMessages] = useState<string[]>([])

  return (
    <>
      <div className="bg-white h-screen w-screen">
        {/* Input Section */}
        <div className="flex items-center justify-center">
          {/* Text input box */}
          <input 
            type="text"
            placeholder="Enter your prompt"
            value = {input}
            onChange={(e) => setInput(e.target.value)
            //Clearing the input after sending
            onKeyDown = {(event: React.KeyboardEvent<HTMLInputElement) => {
              if(event.key === 'Enter' && input.trim() !== ''){
                fetchFromAPI();
                setInput('');
              }
            }}
            }
          />
          {/* Button */}
          <button onClick={fetchFromAPI}>Send</button>
          {/* Display message */}
          <div className="flex flex-col items-center">
            {messages.map((message: string, index: number) => (
              <div key={index}>{message}</div>
            ))}
          </div>
        </div>
      </div>
    </>
  )
}

export default App
