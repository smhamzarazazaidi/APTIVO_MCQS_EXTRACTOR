import { InlineMath, BlockMath } from 'react-katex';

/**
 * Renders text with LaTeX support.
 * Checks for $...$ for inline and $$...$$ for block math.
 */
const LatexRenderer = ({ text }) => {
    if (!text) return null;

    // Very basic parser for the sake of demo
    const parts = text.split(/(\$\$.*?\$\$|\$.*?\$)/g);

    return (
        <span>
            {parts.map((part, i) => {
                if (part.startsWith('$$') && part.endsWith('$$')) {
                    return <BlockMath key={i}>{part.slice(2, -2)}</BlockMath>;
                }
                if (part.startsWith('$') && part.endsWith('$')) {
                    return <InlineMath key={i}>{part.slice(1, -1)}</InlineMath>;
                }
                return <span key={i}>{part}</span>;
            })}
        </span>
    );
};

export default function MCQTable({ mcqs }) {
    if (!mcqs.length) return null;

    return (
        <div className="glass overflow-hidden border border-white/10">
            <div className="overflow-x-auto max-h-[800px] overflow-y-auto">
                <table className="w-full text-left border-collapse">
                    <thead>
                        <tr className="bg-white/5 border-b border-white/10 sticky top-0 z-20 backdrop-blur-sm">
                            <th className="px-6 py-4 text-xs font-bold text-gray-400 uppercase tracking-widest">Question</th>
                            <th className="px-6 py-4 text-xs font-bold text-gray-400 uppercase tracking-widest whitespace-nowrap">Options (A-D)</th>
                            <th className="px-6 py-4 text-xs font-bold text-gray-400 uppercase tracking-widest">Answer</th>
                            <th className="px-6 py-4 text-xs font-bold text-gray-400 uppercase tracking-widest">Classification</th>
                            <th className="px-6 py-4 text-xs font-bold text-gray-400 uppercase tracking-widest">Difficulty</th>
                        </tr>
                    </thead>
                    <tbody>
                        {mcqs.map((mcq, idx) => (
                            <tr key={idx} className="mcq-row border-b border-white/5">
                                <td className="px-6 py-6 min-w-[400px]">
                                    <div className="text-white font-medium mb-3 leading-relaxed">
                                        <LatexRenderer text={mcq.question} />
                                    </div>
                                    {mcq.explanation && (
                                        <div className="text-xs text-gray-500 bg-white/5 p-3 rounded-lg border border-white/5">
                                            <span className="text-aptivo-500 font-bold mr-2 uppercase tracking-tighter">Explanation:</span>
                                            <LatexRenderer text={mcq.explanation} />
                                        </div>
                                    )}
                                </td>
                                <td className="px-6 py-6 min-w-[250px] space-y-2">
                                    <div className={`text-sm py-1.5 px-3 rounded-lg border ${mcq.correct_option === 'A' ? 'bg-aptivo-600/20 border-aptivo-500/50 text-aptivo-200' : 'bg-white/5 border-white/10 text-gray-400'}`}>
                                        <span className="font-bold mr-2">A)</span> <LatexRenderer text={mcq.optionA} />
                                    </div>
                                    <div className={`text-sm py-1.5 px-3 rounded-lg border ${mcq.correct_option === 'B' ? 'bg-aptivo-600/20 border-aptivo-500/50 text-aptivo-200' : 'bg-white/5 border-white/10 text-gray-400'}`}>
                                        <span className="font-bold mr-2">B)</span> <LatexRenderer text={mcq.optionB} />
                                    </div>
                                    <div className={`text-sm py-1.5 px-3 rounded-lg border ${mcq.correct_option === 'C' ? 'bg-aptivo-600/20 border-aptivo-500/50 text-aptivo-200' : 'bg-white/5 border-white/10 text-gray-400'}`}>
                                        <span className="font-bold mr-2">C)</span> <LatexRenderer text={mcq.optionC} />
                                    </div>
                                    <div className={`text-sm py-1.5 px-3 rounded-lg border ${mcq.correct_option === 'D' ? 'bg-aptivo-600/20 border-aptivo-500/50 text-aptivo-200' : 'bg-white/5 border-white/10 text-gray-400'}`}>
                                        <span className="font-bold mr-2">D)</span> <LatexRenderer text={mcq.optionD} />
                                    </div>
                                </td>
                                <td className="px-6 py-6">
                                    <div className="w-10 h-10 rounded-full bg-aptivo-600 flex items-center justify-center font-black text-white shadow-lg shadow-aptivo-600/30">
                                        {mcq.correct_option}
                                    </div>
                                </td>
                                <td className="px-6 py-6 text-sm">
                                    <p className="text-white font-bold">{mcq.subject}</p>
                                    <p className="text-gray-400">{mcq.topic}</p>
                                    <p className="text-gray-500 text-xs mt-1 italic">{mcq.subtopic || 'No Subtopic'}</p>
                                </td>
                                <td className="px-6 py-6">
                                    {mcq.difficulty === 'Easy' && <span className="badge-easy">Easy</span>}
                                    {mcq.difficulty === 'Medium' && <span className="badge-medium">Medium</span>}
                                    {mcq.difficulty === 'Hard' && <span className="badge-hard">Hard</span>}
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
}
