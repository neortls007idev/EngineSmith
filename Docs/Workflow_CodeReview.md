# How to Conduct AI Code Reviews

After running successful tests (`UnitTests.exe`), you should perform an AI code review.

## Steps

1. **Prepare Context**: Run the preparation script to gather relevant code.
   ```bash
   python Tools/prepare_ai_review.py > review_context.txt
   ```

2. **Submit to Agents**: Copy the content of `review_context.txt` and paste it into your AI assistant (Gemini, ChatGPT, Claude, etc.) with the following prompt:

   > "You are a Senior C++ Engineer. Review the following code for:
   > 1. Safety (memory leaks, pointer validity).
   > 2. Performance (unnecessary copies, algorithmic complexity).
   > 3. Modern C++ Practices (C++20 usage).
   > 4. Architecture (Solid principles).
   > Provide specific code snippets for improvements."

3. **Iterate**: Apply the feedback and re-run `UnitTests.exe`.
