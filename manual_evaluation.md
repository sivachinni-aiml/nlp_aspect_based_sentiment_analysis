# Manual Evaluation: Aspect-Based Sentiment Analysis of WhatsApp Reviews

**Assignment:** NLP Applications, Assignment 1, PS-3  
**Model reported in experiment:** Qwen 2.5 3B via Ollama  
**Dataset:** 300 collected WhatsApp reviews; 244 eligible after preprocessing; 100 analyzed; 0 missing ratings.  
**Evaluation basis:** The challenge section evaluates the final Prayogshala `challenge.json` supplied after the 100-review run. Other examples, mismatch counts, and error cases below were assessed from the earlier uploaded results and **must be rechecked against the final output files before being presented as final-run findings**. This is a qualitative audit, not a measured accuracy score over all 100 reviews.

## 1. Five-review manual evaluation (earlier uploaded run; verify against final outputs)

| Review ID (prefix) | Review excerpt | Predicted overall | Manual overall | Aspect and evidence assessment |
|---|---|---|---|---|
| `fa180002` | “Very good” | Positive | Positive | `Other / Positive` is defensible as general praise; no specific app feature is mentioned. |
| `dc9a6f4d` | “whatssap is good” | Positive | Positive | `User Interface / Positive` is unsupported. Prefer `Other / Positive` for general app praise. |
| `457cfc04` | “every video gets downloaded twice… if i disable media visibility…” | Negative | Negative | Video duplication and gallery visibility are correctly detected as complaints. `Performance` and `Ease of Use` are plausible, although the former may also be categorized under `Reliability`. Rating 4 versus negative text is a possible mismatch, not proof of an incorrect rating. |
| `71ade78e` | “perfect” | Positive | Positive | `User Interface / Positive` is unsupported. Prefer `Other / Positive`. |
| `bebb1a38` | “favorite App which is good for many people while talking, sending messages…” | Neutral | Positive | “favorite” and “good” express positive sentiment. `Performance / Neutral` is not supported by the text; `Features / Positive` for messaging or `Other / Positive` for general praise is more defensible. |

**Five-example finding:** The saved overall labels agree with this manual assessment for 4 of 5 examples. This is **not** an estimate of accuracy across the 100-review dataset. Aspect-label quality is weaker: several generic compliments were assigned to `User Interface` without feature-specific evidence.

## 2. Challenge review evaluation (final Prayogshala run)

**Review:** “The new design is attractive and navigation is much easier. Search is still slow, and the app freezes when I upload photos. I like the new sharing options, but I cannot recommend the app until the crashes are fixed.”

The final `outputs/challenge.json` shared for this evaluation predicts **Negative** overall sentiment (reported confidence **0.8**). Its justification recognizes the positive design/navigation feedback and the more consequential slow search, freezing, and crashes. The stated critical issue is **“crashes”**, which is consistent with the reviewer's refusal to recommend the app.

| Opinion | Manual aspect / sentiment | Final model result | Assessment |
|---|---|---|---|
| “The new design is attractive” | User Interface / Positive | User Interface / Positive, but evidence also includes navigation | Correct category; evidence combines two opinions |
| “navigation is much easier” | Ease of Use / Positive | No separate Ease of Use entry | Missing distinct aspect |
| “Search is still slow” | Performance / Negative | Performance / Negative | Correct, concise evidence |
| “the app freezes when I upload photos” | Reliability / Negative | Reliability / Negative **four times**, with identical evidence | Correct category but duplicated three extra times |
| “I like the new sharing options” | Features / Positive | Features / Positive | Correct |

**Aspect completeness:** Four of the five expected distinct aspect categories appear; the missing category is **Ease of Use**. Seven aspect objects are returned because Reliability is repeated four times. Repetition must not be interpreted as four separate reliability complaints.

**Observations:** The final output lists search, photo upload, and crashes as usability issues, but omits praise observations for design, navigation, and sharing options. The photo-upload and crashes observations reuse the same freezing evidence, so they should not automatically be counted as independent complaints.

**Overall reasoning:** Negative is defensible despite three positive opinions because the review explicitly says it cannot recommend the app until crashes are fixed. The final justification is improved compared with the earlier run, but the aspect extraction remains incomplete and partially redundant. Confidence values are model estimates, not calibrated probabilities.

**Manual conclusion:** Keep the final generated JSON unchanged as an authentic model result; document the missing Ease of Use aspect, combined User Interface evidence, repeated Reliability entries, and omitted praise observations as model limitations. Do not silently edit the generated output to make it appear perfect.

## 3. Additional observed model errors (earlier uploaded run; verify against final outputs)

- Review `9e4f7347` (“no Best”): the model assigns seven negative aspects using the same vague evidence “no”. There is no basis for assigning all seven specific aspects.
- Review `13896531` (“very slow😯”): the model's topics and observations include crashes, search, navigation, and photo uploads, none of which are explicitly mentioned. Only general slowness is supported.
- Review `60f33ce6` (“happy”): the model assigns seven Neutral aspect labels, although the text contains no aspect-specific evidence and suggests general positive sentiment.
- Review `94225370` (“It's perfect for messaging your friends and family members”): the model predicts Neutral despite explicit positive wording.
- Review `7c6dc1e8` (Arabic review): the saved output reports Positive customer support, but the text states that channels were deleted and support did not solve the problem. This illustrates a multilingual interpretation failure.
- Review `af23a6cb` (doctor appointment): the model invents a WhatsApp appointment-scheduling usability issue from text unrelated to WhatsApp functionality.

These errors show why verifying that an evidence string appears verbatim in the review is necessary but insufficient: the *meaning* of the evidence must also support the aspect, sentiment, and topic.

## 4. Rating-versus-text analysis (earlier uploaded run; verify against final outputs)

The consolidated report flags **54 possible mismatches among 100 rated reviews**. This is a diagnostic count, **not** 54 proven model errors or 54 incorrect user ratings. Examples:

- `457cfc04`: 4-star rating, but the text complains about duplicated downloads and gallery visibility; a meaningful possible mismatch.
- `cbadf8d2`: 1-star rating, but “lovely 😍😍” is positive; possible mismatch.
- `8604a33c`: 5-star rating, but the text complains about delayed messages; possible mismatch.
- `bebb1a38`: 5-star rating and positive wording, but the model predicts Neutral; likely a model classification error rather than a genuine disagreement.
- `805d7d37`: 5-star rating and text consisting only of a name; Neutral is a reasonable text-only result, but this is insufficient textual evidence rather than a clear contradiction.

**Interpretation:** Ratings are withheld from the LLM during text classification and compared afterward. Distinguish genuine mixed feedback, sparse/ambiguous text, and model errors before reporting mismatch counts as product insights.

## 5. Limitations and recommendations

1. **Prompt grounding:** Explicitly require all mentioned positive and negative aspects, prohibit unsupported aspect labels, and use `Other` for generic praise when appropriate.
2. **Observation validation:** Check that each generated complaint or feature request is semantically entailed by its evidence, not merely accompanied by an exact quote.
3. **Sentiment consistency:** Add few-shot examples for “good”, “nice”, “perfect”, “happy”, mixed opinions, and unclear text. Do not equate brevity with Neutral.
4. **Multilingual coverage:** Test reviews in Arabic, Bengali, and other languages separately; record uncertainty or use a capable multilingual model.
5. **Data quality:** Many app-store reviews are one-word, emoji-only, names, or off-topic. Consider an explicit relevance/informativeness flag while retaining transparent dataset counts.
6. **Topic normalization:** Merge synonyms only after checking evidence; do not report invented topics as recurring complaints.
7. **Prioritization:** Combine frequency with severity and impact. Crashes, data loss, and messaging failures deserve priority over themes or cosmetic requests even when less frequent.
8. **Confidence:** Model-supplied scores are subjective and uncalibrated. Do not interpret a score of 1.0 as certainty.
9. **Reproducibility:** Preserve original `outputs/` as the baseline. After changing the prompt or code, run into a **new output directory** to avoid checkpoint-signature conflicts, and regenerate charts and report from the new results.

## 6. Conclusion

The project demonstrates an operational LLM-based aspect-sentiment pipeline with structured outputs, preprocessing, rating comparison, visualizations, and checkpointing. Manual inspection identifies genuine weaknesses in aspect coverage, generic-praise handling, hallucinated topics, and multilingual interpretation. The final challenge response has improved but still misses Ease of Use, repeats Reliability four times, and omits positive observations. The group should preserve these genuine outputs and disclose the remaining limitations. This evaluation documents observed errors honestly rather than claiming unverified accuracy.
