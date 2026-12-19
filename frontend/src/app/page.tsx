
"use client";

import { useState } from "react";

export default function Home() {
  const [message, setMessage] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);

  async function askAI() {
    if (!message.trim() || loading) return;

    setLoading(true);
    setAnswer("");

    try {
      const response = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL}/chat`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({ message }),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "AI request failed");
      }

      setAnswer(data.response);
    } catch (error) {
      setAnswer(
        error instanceof Error
          ? error.message
          : "Something went wrong."
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="min-h-screen bg-[#0b1020] text-white p-6 md:p-12">
      <div className="max-w-4xl mx-auto">
        <header className="mb-12">
          <h1 className="text-4xl font-bold text-emerald-400">
            CodeMind AI
          </h1>
          <p className="text-gray-400 mt-2">
            Your private local coding assistant.
          </p>
        </header>

        <section className="rounded-2xl border border-gray-700 p-5 bg-[#111a2d]">
          <label className="block mb-3 font-medium">
            Ask CodeMind
          </label>

          <textarea
            value={message}
            onChange={(e) => setMessage(e.target.value)}
            placeholder="Build a Python application..."
            className="w-full h-40 rounded-xl bg-[#080d19] p-4 outline-none border border-gray-700 focus:border-emerald-400"
          />

          <button
            onClick={askAI}
            disabled={loading || !message.trim()}
            className="mt-4 rounded-xl bg-emerald-500 px-6 py-3 text-black font-semibold disabled:opacity-50"
          >
            {loading ? "Thinking..." : "Generate"}
          </button>
        </section>

        {answer && (
          <section className="mt-8 rounded-2xl border border-gray-700 bg-[#111a2d] p-6">
            <h2 className="text-xl font-semibold text-emerald-400 mb-4">
              CodeMind Response
            </h2>

            <pre className="whitespace-pre-wrap break-words text-gray-200 font-sans">
              {answer}
            </pre>
          </section>
        )}
      </div>
    </main>
  );
}
