import { Download, Layout } from 'lucide-react';

export default function Header({ onDownload, mcqCount }) {
    return (
        <header className="border-b border-white/10 bg-gray-950/50 backdrop-blur-md sticky top-0 z-50">
            <div className="max-w-screen-2xl mx-auto px-4 sm:px-6 lg:px-8 h-20 flex items-center justify-between">
                <div className="flex items-center gap-3">
                    <div className="w-10 h-10 bg-blue-600 rounded-xl flex items-center justify-center shadow-lg">
                        <Layout className="text-white w-6 h-6" />
                    </div>
                    <div>
                        <h1 className="text-xl font-extrabold text-white">
                            APTIVO <span className="text-blue-500 text-sm font-medium ml-1">MCQ ENGINE</span>
                        </h1>
                        <p className="text-xs text-gray-400">Local-First Processing</p>
                    </div>
                </div>

                <div className="flex items-center gap-4">
                    {mcqCount > 0 && (
                        <button
                            onClick={onDownload}
                            className="flex items-center gap-2 px-6 py-2.5 rounded-xl text-sm font-bold bg-emerald-600 hover:bg-emerald-700 text-white shadow-lg animate-bounce-short transition-all"
                        >
                            <Download className="w-4 h-4" />
                            Download Excel ({mcqCount})
                        </button>
                    )}
                </div>
            </div>
        </header>
    );
}
