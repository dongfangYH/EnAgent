'use client';

import React, { useEffect, useRef } from 'react';
import { practiceAPI } from '@/lib/api';
import { useUser } from '@/lib/useUser';
import { usePractice } from '@/lib/usePractice';

export const PracticeInterface = () => {
  const { user } = useUser();
  const { messages, setMessages, inputValue, setInputValue, isLoading, setIsLoading, currentChineseSentence, setCurrentChineseSentence, hasStarted, setHasStarted } = usePractice();
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const startPractice = async () => {
    if (!user) return;
    setIsLoading(true);

    try {
      const response = await practiceAPI.generateSentence(user.id);
      const sentence = response.data.chinese_sentence;
      setCurrentChineseSentence(sentence);
      setMessages([
        {
          type: 'agent',
          content: `Translate this sentence to English: ${sentence}`,
          timestamp: new Date(),
        },
      ]);
      setHasStarted(true);
    } catch (error: any) {
      setMessages([
        {
          type: 'agent',
          content: 'Error: Could not start practice session.',
          timestamp: new Date(),
        },
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  const submitTranslation = async () => {
    if (!user || !inputValue.trim() || !currentChineseSentence) return;

    const userMessage = {
      type: 'user' as const,
      content: inputValue,
      timestamp: new Date(),
    };
    setMessages([...messages, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      const response = await practiceAPI.evaluateTranslation(
        user.id,
        currentChineseSentence,
        inputValue
      );

      const evaluation = response.data;
      const agentResponse = `
Score: ${evaluation.total_score}/100

Dimension Scores:
- Grammar: ${evaluation.scores.grammar}/20
- Vocabulary: ${evaluation.scores.vocabulary}/20
- Accuracy: ${evaluation.scores.accuracy}/20
- Fluency: ${evaluation.scores.fluency}/20
- Completeness: ${evaluation.scores.completeness}/20

Errors Found:
${evaluation.errors.map((e: any) => `- ${e.type}: ${e.description}`).join('\n')}

Suggestions:
${evaluation.suggestions.map((s: string) => `- ${s}`).join('\n')}

Better Expression:
${evaluation.better_english}
      `;

      setMessages([
        ...messages,
        userMessage,
        {
          type: 'agent' as const,
          content: agentResponse,
          timestamp: new Date(),
        },
      ]);

      // Generate next sentence
      setTimeout(() => {
        generateNextSentence();
      }, 2000);
    } catch (error: any) {
      setMessages([
        ...messages,
        userMessage,
        {
          type: 'agent' as const,
          content: 'Error evaluating translation. Please try again.',
          timestamp: new Date(),
        },
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  const generateNextSentence = async () => {
    if (!user) return;
    setIsLoading(true);

    try {
      const response = await practiceAPI.generateSentence(user.id);
      const sentence = response.data.chinese_sentence;
      setCurrentChineseSentence(sentence);
      setMessages([
        ...messages,
        {
          type: 'agent' as const,
          content: `Next sentence: ${sentence}`,
          timestamp: new Date(),
        },
      ]);
    } catch (error: any) {
      setMessages([
        ...messages,
        {
          type: 'agent' as const,
          content: 'Error generating next sentence.',
          timestamp: new Date(),
        },
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-screen bg-white rounded-lg shadow-lg">
      {!hasStarted ? (
        <div className="flex items-center justify-center h-full">
          <button
            onClick={startPractice}
            className="px-6 py-3 bg-blue-500 text-white rounded-lg font-semibold hover:bg-blue-600 transition"
          >
            Start Practice Session
          </button>
        </div>
      ) : (
        <>
          <div className="flex-1 overflow-y-auto p-6 space-y-4">
            {messages.map((msg, idx) => (
              <div
                key={idx}
                className={`flex ${msg.type === 'user' ? 'justify-end' : 'justify-start'}`}
              >
                <div
                  className={`max-w-xs lg:max-w-md px-4 py-3 rounded-lg ${
                    msg.type === 'user'
                      ? 'bg-blue-500 text-white'
                      : 'bg-gray-200 text-gray-800'
                  } whitespace-pre-wrap`}
                >
                  {msg.content}
                </div>
              </div>
            ))}
            {isLoading && (
              <div className="flex justify-start">
                <div className="bg-gray-200 text-gray-800 px-4 py-3 rounded-lg flex items-center gap-2">
                  <div className="flex gap-1">
                    <div className="w-2 h-2 bg-gray-600 rounded-full animate-bounce" style={{ animationDelay: '0s' }}></div>
                    <div className="w-2 h-2 bg-gray-600 rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
                    <div className="w-2 h-2 bg-gray-600 rounded-full animate-bounce" style={{ animationDelay: '0.4s' }}></div>
                  </div>
                  <span className="text-sm">Evaluating your translation...</span>
                </div>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>

          <div className="border-t border-gray-300 p-4 flex gap-2">
            <input
              type="text"
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && !isLoading && submitTranslation()}
              placeholder="Enter your translation..."
              className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 disabled:bg-gray-100"
              disabled={isLoading}
            />
            <button
              onClick={submitTranslation}
              className={`px-6 py-2 rounded-lg font-semibold transition flex items-center gap-2 ${
                isLoading || !inputValue.trim()
                  ? 'bg-gray-400 text-white cursor-not-allowed'
                  : 'bg-blue-500 text-white hover:bg-blue-600'
              }`}
              disabled={isLoading || !inputValue.trim()}
            >
              {isLoading ? (
                <>
                  <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
                  Submitting...
                </>
              ) : (
                'Submit'
              )}
            </button>
          </div>
        </>
      )}
    </div>
  );
};
