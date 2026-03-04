import { useRef, useState } from 'react';
import { Upload, FileText, Loader2, Files } from 'lucide-react';

export default function UploadZone({ onUpload, loading, progress }) {
    const [isDragging, setIsDragging] = useState(false);
    const fileInputRef = useRef(null);

    const handleDragOver = (e) => {
        e.preventDefault();
        setIsDragging(true);
    };

    const handleDragLeave = () => {
        setIsDragging(false);
    };

    const handleDrop = (e) => {
        e.preventDefault();
        setIsDragging(false);
        const files = Array.from(e.dataTransfer.files);
        if (files.length) onUpload(files);
    };

    const handleFileChange = (e) => {
        const files = Array.from(e.target.files);
        if (files.length) onUpload(files);
    };

    return (
        <div className="space-y-4">
            <div
                onDragOver={handleDragOver}
                onDragLeave={handleDragLeave}
                onDrop={handleDrop}
                onClick={() => !loading && fileInputRef.current?.click()}
                className={`glass p-12 flex flex-col items-center justify-center border-2 border-dashed transition-all duration-300 cursor-pointer group
          ${isDragging ? 'border-aptivo-500 bg-aptivo-500/5' : 'border-white/10 hover:border-white/20 hover:bg-white/5'}
          ${loading ? 'pointer-events-none opacity-80' : ''}`}
            >
                <input
                    type="file"
                    ref={fileInputRef}
                    onChange={handleFileChange}
                    multiple
                    accept=".pdf,.png,.jpg,.jpeg,.docx"
                    className="hidden"
                />

                <div className="relative mb-6">
                    <div className="absolute inset-0 bg-aptivo-600/20 rounded-full blur-2xl group-hover:bg-aptivo-600/30 transition-all" />
                    <div className="relative w-20 h-20 bg-gray-900 border border-white/10 rounded-3xl flex items-center justify-center shadow-2xl">
                        {loading ? (
                            <Loader2 className="w-10 h-10 text-aptivo-500 animate-spin" />
                        ) : (
                            <Upload className="w-10 h-10 text-aptivo-400 group-hover:scale-110 transition-transform" />
                        )}
                    </div>
                </div>

                <div className="text-center">
                    <h3 className="text-xl font-bold text-white mb-2">
                        {loading ? 'Processing Documents...' : 'Upload Files for Extraction'}
                    </h3>
                    <p className="text-gray-400 max-w-sm mx-auto text-sm">
                        Drag and drop your PDFs, Images or Word documents here.
                        AI will automatically extract and classify every MCQ.
                    </p>
                </div>

                <div className="mt-8 flex gap-4 text-xs font-medium text-gray-500 uppercase tracking-widest">
                    <span className="flex items-center gap-1.5"><FileText className="w-4 h-4" /> PDF</span>
                    <span className="flex items-center gap-1.5"><Files className="w-4 h-4" /> WORD</span>
                    <span className="flex items-center gap-1.5"><Upload className="w-4 h-4" /> IMAGES</span>
                </div>
            </div>

            {loading && progress && (
                <div className="glass p-4 text-center">
                    <div className="flex items-center justify-center gap-3 text-sm font-medium text-aptivo-400">
                        <div className="w-5 h-5 border-2 border-aptivo-500 border-t-transparent rounded-full animate-spin" />
                        {progress}
                    </div>
                    <div className="mt-3 w-full bg-white/5 rounded-full h-1.5 overflow-hidden">
                        <div className="h-full bg-aptivo-600 animate-pulse w-3/4 rounded-full" />
                    </div>
                </div>
            )}
        </div>
    );
}
