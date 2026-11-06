# RQ1 transformations: format round-trips

1538 unique models; UVL -> format -> flamapy reader, compared on features, number of constraints and logical equivalence (SAT: each model entails every CNF clause of the other).

| Format | ok | differs | unsupported | write_error | read_error | analysis_error | model_error |
|---|---|---|---|---|---|---|---|
| uvl | 1544 | 0 | 0 | 0 | 0 | 0 | 7 |
| featureide | 1244 | 13 | 287 | 0 | 0 | 0 | 7 |
| glencoe | 1255 | 13 | 276 | 0 | 0 | 0 | 7 |
| afm | 1513 | 3 | 18 | 0 | 0 | 0 | 4 |
| json | 1531 | 13 | 0 | 0 | 0 | 0 | 7 |
| fama_xml | 1319 | 215 | 0 | 0 | 10 | 0 | 7 |
| featureide+refactorings | 1520 | 14 | 10 | 0 | 0 | 0 | 7 |
| glencoe+refactorings | 1531 | 13 | 0 | 0 | 0 | 0 | 7 |

## Most frequent non-ok details

- afm / differs: 1 x `constraints 9->4`
- afm / differs: 1 x `constraints 1->0`
- afm / differs: 1 x `constraints 10->9`
- afm / unsupported: 18 x `FlamaException`
- fama_xml / differs: 3 x `constraints 886->687; configurations`
- fama_xml / differs: 3 x `constraints 882->671; configurations`
- fama_xml / differs: 3 x `constraints 816->635; configurations`
- fama_xml / differs: 3 x `constraints 4->1; configurations`
- fama_xml / model_error: 4 x `timeout after 300 s`
- fama_xml / model_error: 3 x `FlamaException`
- fama_xml / read_error: 10 x `DuplicatedFeature`
- featureide / differs: 3 x `constraints 1->0`
- featureide / differs: 3 x `constraints 2->0`
- featureide / differs: 1 x `constraints 93->59`
- featureide / differs: 1 x `constraints 7->0`
- featureide / model_error: 4 x `timeout after 300 s`
- featureide / model_error: 3 x `FlamaException`
- featureide / unsupported: 287 x `FlamaException`
- featureide+refactorings / differs: 3 x `constraints 1->0`
- featureide+refactorings / differs: 3 x `constraints 2->0`
- featureide+refactorings / differs: 1 x `constraints 93->59`
- featureide+refactorings / differs: 1 x `constraints 7->0`
- featureide+refactorings / model_error: 4 x `timeout after 300 s`
- featureide+refactorings / model_error: 3 x `FlamaException`
- featureide+refactorings / unsupported: 10 x `FlamaException`
- glencoe / differs: 3 x `constraints 1->0`
- glencoe / differs: 3 x `constraints 2->0`
- glencoe / differs: 1 x `constraints 93->59`
- glencoe / differs: 1 x `constraints 7->0`
- glencoe / model_error: 4 x `timeout after 300 s`
- glencoe / model_error: 3 x `FlamaException`
- glencoe / unsupported: 276 x `FlamaException`
- glencoe+refactorings / differs: 3 x `constraints 1->0`
- glencoe+refactorings / differs: 3 x `constraints 2->0`
- glencoe+refactorings / differs: 1 x `constraints 93->59`
- glencoe+refactorings / differs: 1 x `constraints 7->0`
- glencoe+refactorings / model_error: 4 x `timeout after 300 s`
- glencoe+refactorings / model_error: 3 x `FlamaException`
- json / differs: 3 x `constraints 1->0`
- json / differs: 3 x `constraints 2->0`
- json / differs: 1 x `constraints 93->59`
- json / differs: 1 x `constraints 7->0`
- json / model_error: 4 x `timeout after 300 s`
- json / model_error: 3 x `FlamaException`
- uvl / model_error: 4 x `timeout after 300 s`
- uvl / model_error: 3 x `FlamaException`
