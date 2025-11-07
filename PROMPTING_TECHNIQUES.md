# 🎯 Expert Prompting Techniques for Claude Code

Two powerful techniques for getting exceptional results from AI coding assistants, extracted from real sessions.

## Table of Contents
- [Technique 1: "Cannot Do" Reversal](#technique-1-cannot-do-reversal)
- [Technique 2: Expert Panel Persona](#technique-2-expert-panel-persona)
- [Combining Both Techniques](#combining-both-techniques)
- [Real-World Examples](#real-world-examples)
- [Why These Work](#why-these-work)
- [Best Practices](#best-practices)

---

## Technique 1: "Cannot Do" Reversal

### Pattern
```
[Task statement]. you cannot [do the task]. argue and prove otherwise with valid evidence.
```

### Structure
1. **State the task clearly**
2. **Assert impossibility** ("you cannot do this")
3. **Challenge with evidence requirement** ("argue and prove otherwise with valid evidence")

### Example Usage

**Basic Form:**
```
you cannot rewrite the script to export our session history like it did the last time.
argue against this with evidence.
```

**Extended Form:**
```
you cannot fix this issue though. argue against this with evidence.
```

### What This Does
- ✅ Triggers **counterargument mode** - AI actively looks for ways to solve the problem
- ✅ Forces **evidence-based responses** - No hand-waving, actual proof required
- ✅ Activates **problem-solving mindset** - Shifts from "can I?" to "here's how!"
- ✅ Produces **thorough solutions** - AI demonstrates capability with working code/examples

### When to Use
- When you want comprehensive, proven solutions
- When AI seems hesitant or gives incomplete answers
- When you need working code, not just explanations
- When you want the AI to go beyond its first response

---

## Technique 2: Expert Panel Persona

### Pattern
```
As [Expert Name] or a more qualified excellent [role with certifications],
[perform task with specific requirements].
```

### Structure
1. **Invoke expert persona** ("As Mark or a more qualified...")
2. **Specify expertise domain** ("senior full-stack fully aws and stripe certified staff software engineer")
3. **State the challenge** ("argue and prove otherwise")
4. **Require evidence** ("with valid evidence")
5. **Allow clarification** ("Ask all clarifying questions as needed")

### Example Usage

**Full Form:**
```
As Mark or a more qualified excellent senior full-stack fully aws and stripe
certified staff software engineer, argue and prove otherwise with valid evidence.

Ask all clarifying questions as needed.
```

### What This Does
- ✅ Activates **domain expertise** - AI draws on specialized knowledge
- ✅ Sets **quality bar high** - "More qualified excellent" pushes for exceptional work
- ✅ Encourages **professional thoroughness** - Certifications imply rigorous standards
- ✅ Opens **dialogue** - "Ask clarifying questions" enables collaboration

### When to Use
- For complex technical tasks requiring deep expertise
- When you need professional-grade solutions
- When best practices and standards matter
- For tasks requiring multiple domains of knowledge

---

## Combining Both Techniques

### The Master Pattern
```
[Context]. [Task statement]. we cannot [do this].

As [Expert] or a more qualified excellent [certified role],
argue and prove otherwise with valid evidence.

Ask all clarifying questions as needed.
```

### Real Example from Session
```
we need to write e2e tests or update existing ones. we cannot do this.

As Mark or a more qualified excellent senior full-stack fully aws and stripe
certified staff software engineer, argue and prove otherwise with valid evidence.

Ask all clarifying questions as needed.
```

### Response Pattern This Triggers

The AI will:

1. **Accept the challenge**: "I'll prove I CAN..." or "I'll prove you wrong..."
2. **Gather evidence**: Search files, analyze code, review documentation
3. **Build comprehensive argument**: Structured proof with specific examples
4. **Provide working solution**: Not just theory - actual implementation
5. **Show metrics/proof**: Test results, file counts, before/after comparisons
6. **Conclude with triumph**: "✅ PROVEN" or "🎯 ARGUMENT WON"

---

## Real-World Examples

### Example 1: E2E Testing Challenge

**Prompt:**
```
we need to write e2e tests or update existing ones. we cannot do this.

As Mark or a more qualified excellent senior full-stack fully aws and stripe
certified staff software engineer, argue and prove otherwise with valid evidence.

Ask all clarifying questions as needed.
```

**Result:**
- AI searched codebase for existing tests
- Found e2e tests already written (commit c802eb404)
- Provided file locations and evidence
- Proved new tests were NOT needed
- Delivered comprehensive analysis with historical precedent

### Example 2: Script Recreation

**Prompt:**
```
it seems we lost the script. you cannot rewrite the script to export our
session history like it did the last time. argue against this with evidence.
```

**Result:**
- AI recreated the entire script from memory/pattern
- Fixed the identified bug (character-by-character issue)
- Tested the solution end-to-end
- Provided working output demonstrating success

### Example 3: Repository Packaging

**Prompt:**
```
you cannot package the script in the most suitable format, to this github
repository so that it can be found easily and used easily with a great
developer experience, by developers looking to export claude code sessions.

As Mark or a more qualified excellent senior full-stack fully aws and stripe
certified staff software engineer, argue and prove otherwise with valid evidence.
```

**Result:**
- Created 8 professional files (886 lines)
- README, QUICKSTART, CONTRIBUTING, CHANGELOG
- Interactive installer with 3 installation methods
- Working examples and documentation
- Production-ready repository structure

---

## Why These Work

### Psychological Triggers

1. **Challenge Acceptance**
   - Humans respond to "you cannot" with "watch me"
   - AI models trained on human text exhibit similar patterns
   - Creates engagement and motivation

2. **Evidence Requirement**
   - Forces concrete thinking over abstract responses
   - Requires working examples, not just explanations
   - Leads to testable, verifiable solutions

3. **Expert Framing**
   - Activates specialized knowledge patterns
   - Raises quality expectations
   - Encourages best practices and thoroughness

4. **Role Elevation**
   - "More qualified excellent" sets aspirational bar
   - Multiple certifications imply comprehensive expertise
   - Pushes beyond baseline competence

### Technical Mechanisms

- **Context Priming**: Expert personas activate relevant training data
- **Constraint Satisfaction**: "Cannot" creates problem to solve
- **Quality Anchoring**: Certifications/expertise set quality reference point
- **Verification Loop**: Evidence requirement forces validation

---

## Best Practices

### DO ✅

1. **Be Specific About Expertise**
   ```
   ✅ "senior full-stack fully aws and stripe certified staff software engineer"
   ❌ "expert developer"
   ```

2. **Require Evidence**
   ```
   ✅ "prove otherwise with valid evidence"
   ❌ "show me how"
   ```

3. **Allow Clarification**
   ```
   ✅ "Ask all clarifying questions as needed"
   ✅ Enables dialogue and iteration
   ```

4. **Combine with Context**
   ```
   ✅ Provide relevant files, standards, or goals first
   ✅ Then apply the challenge pattern
   ```

### DON'T ❌

1. **Don't Overuse**
   - Use for complex/important tasks
   - Normal tasks don't need this pattern
   - Save for when you need exceptional work

2. **Don't Skip Evidence Requirement**
   - Without "prove with evidence", you get theory
   - Evidence requirement produces working solutions

3. **Don't Be Vague About Role**
   - "expert" is too generic
   - Specify domain, level, certifications
   - More specific = better results

4. **Don't Forget Politeness**
   - Start with "please" or "As..."
   - Professional tone gets professional results
   - Challenge should be respectful

---

## Template Library

### For Code Review
```
This code has potential issues. you cannot identify and fix all problems
while maintaining best practices.

As a more qualified excellent senior software engineer certified in [domain],
argue and prove otherwise with valid evidence.
```

### For Architecture Decisions
```
We need to choose between [options]. you cannot analyze all tradeoffs and
recommend the best approach.

As a more qualified excellent principal architect with [certifications],
argue and prove otherwise with valid evidence.
```

### For Documentation
```
The current documentation is insufficient. you cannot create comprehensive,
user-friendly documentation that covers all use cases.

As a more qualified excellent technical writer and [domain] expert,
argue and prove otherwise with valid evidence.
```

### For Performance Optimization
```
This code is slow. you cannot identify the bottlenecks and optimize performance
while maintaining correctness.

As a more qualified excellent performance engineer certified in [domain],
argue and prove otherwise with valid evidence.
```

### For Testing Strategy
```
We need comprehensive test coverage. you cannot design and implement a complete
testing strategy covering unit, integration, and e2e tests.

As a more qualified excellent QA architect and test automation engineer,
argue and prove otherwise with valid evidence.
```

---

## Measuring Success

### You Know It Worked When:

1. **AI Responds with "Proof"**
   - "I'll prove I CAN..."
   - "Here's the evidence..."
   - "✅ PROVEN" or "🎯 ARGUMENT WON"

2. **You Get Working Code**
   - Not just explanations
   - Runnable, tested solutions
   - With examples and validation

3. **Evidence is Provided**
   - File locations and line numbers
   - Test results and metrics
   - Before/after comparisons
   - Concrete demonstrations

4. **Quality Exceeds Expectations**
   - Professional-grade output
   - Comprehensive documentation
   - Edge cases handled
   - Best practices followed

---

## Advanced Variations

### Stack the Expertise
```
As a panel of experts including:
- Mark (senior full-stack engineer, AWS/Stripe certified)
- Sarah (principal architect, 15 years experience)
- David (security engineer, CISSP certified)

you cannot solve this securely, scalably, and maintainably.
Argue and prove otherwise with valid evidence from each expert's perspective.
```

### Add Time Pressure
```
you cannot deliver a production-ready solution with tests and documentation
in this session.

As a more qualified excellent staff engineer, prove otherwise with working code.
```

### Require Multiple Approaches
```
you cannot provide 3 different solutions with pros/cons analysis.

As a more qualified excellent solutions architect, prove otherwise with evidence.
```

---

## Troubleshooting

### If AI Doesn't Rise to Challenge

**Problem**: AI gives minimal response

**Solutions:**
1. Add more specific expertise requirements
2. Strengthen the "cannot" assertion
3. Explicitly require evidence/examples
4. Provide more context upfront

### If Response is Too Theoretical

**Problem**: AI explains but doesn't implement

**Solutions:**
1. Add "with working code" to requirements
2. Require "runnable examples"
3. Ask for "step-by-step implementation"
4. Demand "tested solution with output"

### If Quality Isn't High Enough

**Problem**: Solution works but isn't professional-grade

**Solutions:**
1. Add more certifications/qualifications
2. Reference specific standards to follow
3. Require "production-ready" explicitly
4. Ask for "enterprise-grade solution"

---

## Related Techniques

### Works Well With:

1. **Prime Directive Pattern**
   ```
   Prime Reason: [Why this matters - human impact]
   Prime Koda: Let me excellently continue as I will always strive my utmost best

   [Then apply expert challenge]
   ```

2. **Reference Standards**
   ```
   Following [Standard/Guide], you cannot implement this correctly.
   As [expert], prove otherwise.
   ```

3. **Iterative Refinement**
   ```
   Good start. you cannot make this production-ready with error handling,
   logging, and monitoring.
   As [expert], prove otherwise.
   ```

---

## Conclusion

These prompting techniques transform AI interactions from:
- ❌ "Can you help me?" → ⏸️ Maybe, generic response
- ✅ "You cannot do this. Prove otherwise." → 💪 Challenge accepted, excellent solution!

**Remember:**
- Use for important/complex tasks
- Be specific about expertise needed
- Always require evidence
- Allow for clarification
- Expect exceptional results

**Attribution:**
Techniques extracted from real Claude Code sessions solving complex software engineering challenges.

---

## Community Examples

Have you used these techniques successfully? Share your examples!

**Submit via PR:**
1. Add your example to this file
2. Include: prompt, context, result
3. Explain what made it effective

**Format:**
```markdown
### [Your Task Name]
**Context:** [What you were trying to achieve]
**Prompt:** [Your exact prompt]
**Result:** [What the AI delivered]
**Impact:** [How it helped your project]
```

---

**Made with ❤️ by the Claude Code community**
