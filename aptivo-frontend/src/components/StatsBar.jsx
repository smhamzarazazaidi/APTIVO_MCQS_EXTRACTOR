import { Filter, BarChart3 } from 'lucide-react';

export default function StatsBar({ mcqs, filter, setFilter }) {
    const subjects = [...new Set(mcqs.map((m) => m.subject))];
    const counts = {
        total: mcqs.length,
        easy: mcqs.filter((m) => m.difficulty === 'Easy').length,
        medium: mcqs.filter((m) => m.difficulty === 'Medium').length,
        hard: mcqs.filter((m) => m.difficulty === 'Hard').length,
    };

    return (
        <div className="flex flex-col md:flex-row gap-6 items-center justify-between glass p-6">
            <div className="flex items-center gap-6">
                <div className="flex items-center gap-3">
                    <div className="p-2 bg-aptivo-600/20 rounded-lg">
                        <BarChart3 className="text-aptivo-400 w-5 h-5" />
                    </div>
                    <div>
                        <p className="text-xs text-gray-500 font-bold uppercase tracking-wider">Total MCQs</p>
                        <p className="text-2xl font-black text-white">{counts.total}</p>
                    </div>
                </div>

                <div className="h-10 w-px bg-white/10 hidden md:block" />

                <div className="flex gap-4">
                    <div className="text-center">
                        <p className="text-[10px] text-gray-500 font-bold uppercase mb-1">Easy</p>
                        <span className="badge-easy">{counts.easy}</span>
                    </div>
                    <div className="text-center">
                        <p className="text-[10px] text-gray-500 font-bold uppercase mb-1">Medium</p>
                        <span className="badge-medium">{counts.medium}</span>
                    </div>
                    <div className="text-center">
                        <p className="text-[10px] text-gray-500 font-bold uppercase mb-1">Hard</p>
                        <span className="badge-hard">{counts.hard}</span>
                    </div>
                </div>
            </div>

            <div className="flex items-center gap-4 w-full md:w-auto">
                <div className="relative w-full md:w-48">
                    <Filter className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-500 w-4 h-4" />
                    <select
                        value={filter.subject}
                        onChange={(e) => setFilter({ ...filter, subject: e.target.value })}
                        className="w-full bg-white/5 border border-white/10 rounded-xl py-2 pl-9 pr-4 text-sm focus:outline-none focus:border-aptivo-500 appearance-none"
                    >
                        <option value="">All Subjects</option>
                        {subjects.map((s) => (
                            <option key={s} value={s}>
                                {s}
                            </option>
                        ))}
                    </select>
                </div>

                <div className="relative w-full md:w-40">
                    <select
                        value={filter.difficulty}
                        onChange={(e) => setFilter({ ...filter, difficulty: e.target.value })}
                        className="w-full bg-white/5 border border-white/10 rounded-xl py-2 px-4 text-sm focus:outline-none focus:border-aptivo-500 appearance-none"
                    >
                        <option value="">All Difficulty</option>
                        <option value="Easy">Easy</option>
                        <option value="Medium">Medium</option>
                        <option value="Hard">Hard</option>
                    </select>
                </div>

                <button
                    onClick={() => setFilter({ subject: '', topic: '', difficulty: '' })}
                    className="text-xs text-aptivo-400 hover:text-aptivo-300 font-bold uppercase tracking-tighter"
                >
                    Reset
                </button>
            </div>
        </div>
    );
}
