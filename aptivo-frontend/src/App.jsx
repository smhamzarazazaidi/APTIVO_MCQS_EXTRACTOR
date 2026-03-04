import { useState } from 'react'
import Header from './components/Header.jsx'
import UploadZone from './components/UploadZone.jsx'
import StatsBar from './components/StatsBar.jsx'
import MCQTable from './components/MCQTable.jsx'
import { extractMCQs, downloadExcel } from './api.js'
import toast from 'react-hot-toast'

export default function App() {
    const [mcqs, setMcqs] = useState([])
    const [loading, setLoading] = useState(false)
    const [progress, setProgress] = useState('')
    const [filter, setFilter] = useState({ subject: '', topic: '', difficulty: '' })

    const handleUpload = async (files) => {
        if (!files.length) return

        setLoading(true)
        setMcqs([])
        // We use 'local' by default now so the user isn't asked for a key
        const apiKey = 'local'

        try {
            setProgress('Stage 1/2: Uploading & Local OCR Scanning...')
            const result = await extractMCQs(files, apiKey)

            setProgress('Stage 2/2: Finalizing results...')
            await new Promise(r => setTimeout(r, 800))

            setMcqs(result.mcqs || [])
            toast.success(`Done! Found ${result.total} items.`, { duration: 5000 })
        } catch (err) {
            console.error('Error:', err)
            toast.error('Processing failed. Check if backend is running.')
        } finally {
            setLoading(false)
            setProgress('')
        }
    }

    const handleDownload = async () => {
        if (!mcqs.length) return
        try {
            await downloadExcel(mcqs)
            toast.success('Excel file ready!')
        } catch (err) {
            toast.error('Download failed')
        }
    }

    const filtered = mcqs.filter(m =>
        (!filter.subject || m.subject === filter.subject) &&
        (!filter.topic || m.topic === filter.topic) &&
        (!filter.difficulty || m.difficulty === filter.difficulty)
    )

    return (
        <div className="min-h-screen bg-gray-950">
            <div className="fixed inset-0 overflow-hidden pointer-events-none">
                <div className="absolute top-0 left-1/4 w-96 h-96 bg-blue-600/10 rounded-full blur-3xl" />
                <div className="absolute bottom-0 right-1/4 w-96 h-96 bg-purple-600/10 rounded-full blur-3xl" />
            </div>

            <div className="relative z-10">
                <Header
                    hasKey={true}
                    onKeyClick={() => { }}
                    onDownload={handleDownload}
                    mcqCount={mcqs.length}
                />

                <main className="max-w-screen-2xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-6">
                    <UploadZone onUpload={handleUpload} loading={loading} progress={progress} />

                    {mcqs.length > 0 && (
                        <>
                            <StatsBar mcqs={mcqs} filter={filter} setFilter={setFilter} />
                            <MCQTable mcqs={filtered} onDownload={handleDownload} />
                        </>
                    )}
                </main>
            </div>
        </div>
    )
}
