# Top 10 Prompt Templates

Replace the square-bracket placeholders before using each template.

1. **Summarise:**  
   `Summarise [text] for [audience] in [number] bullet points. Keep the key facts and omit repetition.`

2. **Rewrite:**  
   `Rewrite [text] in a [tone] tone for [audience]. Preserve the meaning and do not add facts.`

3. **Extract data:**  
   `Extract [fields] from the text below. Return a [table/JSON] and use "Not provided" for missing values. Do not guess: [text].`

4. **Generate ideas:**  
   `Generate [number] ideas for [goal]. For each, include [criteria]. Respect these constraints: [constraints].`

5. **Explain simply:**  
   `Explain [concept] to a [audience] using a familiar analogy and one practical example. Avoid unexplained jargon.`

6. **Act as an expert:**  
   `Act as a [role]. Help me with [task]. Consider [criteria] and return [desired output].`

7. **Few-shot classification:**  
   `Classify the input as [labels]. Examples: [example 1] -> [label]; [example 2] -> [label]. Now classify: [input].`

8. **Structured JSON:**  
   `Return valid JSON with exactly these keys: [keys]. Use null for missing values. Do not include text outside the JSON.`

9. **Debug code:**  
   `Review this [language] code. Identify the bug, explain the cause, provide a minimal fix, and give one test case: [code].`

10. **Evaluate with a rubric:**  
    `Evaluate [work] against [criteria]. Score each criterion from 1 to 5, explain the scores, and suggest the three highest-impact improvements.`
