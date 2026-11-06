# BDD variants on the RQ2 models

`pinned` = flamapy-bdd at the pinned develop commit (rq2_main); `opt` = with the BDD
optimizations and the optional `fast` package (flamapy-cudd, native Logic2BDD builder);
`nofast` = the same optimizations without flamapy-cudd (builder `python`). Same machine,
models, operations, 5 repetitions, 300 s timeout and CPUs. Times are first calls (rep 0).

## Coverage

| | pinned | opt | nofast |
|---|---|---|---|
| models | 1538 | 1538 | 1538 |
| BDD compiled (transform success) | 1342 | 1415 | 1399 |
| Satisfiable solved | 1342 | 1415 | 1399 |
| CoreFeatures solved | 1342 | 1415 | 1399 |
| DeadFeatures solved | 1342 | 1415 | 1399 |
| FalseOptionalFeatures solved | 1337 | 1412 | 1399 |
| ConfigurationsNumber solved | 1342 | 1415 | 1399 |

Models compiled by one variant only: pinned 0, opt 16, nofast 0.
Compiled by opt but not pinned: 73; by pinned but not opt: 0; by nofast but not pinned: 57.

## Compile time (median, ms) by number of features

All compiled models of each variant, and in brackets the 1342 models all three compiled.

| Features | pinned | opt | nofast |
|---|---|---|---|
| 1-50 | 12.9 (n=1212) [12.9] | 47.9 (n=1212) [47.9] | 13.4 (n=1212) [13.4] |
| 51-100 | 27.2 (n=112) [27.2] | 56.1 (n=113) [56.0] | 18.8 (n=113) [18.8] |
| 101-200 | 1,383 (n=18) [1,383] | 68.0 (n=23) [65.6] | 38.6 (n=23) [37.1] |
| 201-500 | --- | 663.0 (n=20) [---] | 42,916 (n=20) [---] |
| 501-1000 | --- | 1,198 (n=41) [---] | 90,147 (n=29) [---] |
| 1001-5000 | --- | 6,258 (n=2) [---] | 41,177 (n=2) [---] |
| >5000 | --- | 189,206 (n=4) [---] | --- |

## Paired speed-up on the models all three compiled

Median over models of time(variant) / time(pinned); < 1 = faster than pinned.

| Step | n | opt / pinned | nofast / pinned | opt / nofast |
|---|---|---|---|---|
| transform (compile) | 1342 | 3.62 | 1.03 | 3.48 |
| Satisfiable | 1342 | 1 | 0.813 | 1.23 |
| CoreFeatures | 1342 | 0.45 | 0.483 | 0.974 |
| DeadFeatures | 1342 | 0.401 | 0.447 | 0.954 |
| FalseOptionalFeatures | 1337 | 0.693 | 0.69 | 0.982 |
| ConfigurationsNumber | 1342 | 3.09 | 3.21 | 0.953 |

## Agreement of the results

Feature lists compared as sets; "vs SAT" only on Boolean models. Models the manifest
excludes (e.g. repeated feature names) are left out of every table.

| Comparison | same | different |
|---|---|---|
| opt vs pinned | 6693 | 12 |
| nofast vs pinned | 6693 | 12 |
| pinned vs SAT | 6394 | 7 |
| opt vs SAT | 6689 | 0 |
| nofast vs SAT | 6628 | 0 |

### nofast vs pinned: different results

By operation: CoreFeatures 7, ConfigurationsNumber 5.
* `dataset_20/uvl/model_20101112_864228137.uvl` ConfigurationsNumber
* `dataset_20/uvl/model_20101112_864228137.uvl` CoreFeatures
* `dataset_20/uvl/model_20130307_609838668.uvl` CoreFeatures
* `dataset_20/uvl/model_20140310_1916029542.uvl` ConfigurationsNumber
* `dataset_20/uvl/model_20140310_1916029542.uvl` CoreFeatures
* `dataset_20/uvl/model_20170405_957299568.uvl` ConfigurationsNumber
* `dataset_20/uvl/model_20170405_957299568.uvl` CoreFeatures
* `dataset_20/uvl/model_20171018_1720986032.uvl` CoreFeatures
* `dataset_20/uvl/model_20190824_1440931285.uvl` ConfigurationsNumber
* `dataset_20/uvl/model_20190824_1440931285.uvl` CoreFeatures
* `dataset_20/uvl/model_20191016_1243022077.uvl` ConfigurationsNumber
* `dataset_20/uvl/model_20191016_1243022077.uvl` CoreFeatures

### opt vs pinned: different results

By operation: CoreFeatures 7, ConfigurationsNumber 5.
* `dataset_20/uvl/model_20101112_864228137.uvl` ConfigurationsNumber
* `dataset_20/uvl/model_20101112_864228137.uvl` CoreFeatures
* `dataset_20/uvl/model_20130307_609838668.uvl` CoreFeatures
* `dataset_20/uvl/model_20140310_1916029542.uvl` ConfigurationsNumber
* `dataset_20/uvl/model_20140310_1916029542.uvl` CoreFeatures
* `dataset_20/uvl/model_20170405_957299568.uvl` ConfigurationsNumber
* `dataset_20/uvl/model_20170405_957299568.uvl` CoreFeatures
* `dataset_20/uvl/model_20171018_1720986032.uvl` CoreFeatures
* `dataset_20/uvl/model_20190824_1440931285.uvl` ConfigurationsNumber
* `dataset_20/uvl/model_20190824_1440931285.uvl` CoreFeatures
* `dataset_20/uvl/model_20191016_1243022077.uvl` ConfigurationsNumber
* `dataset_20/uvl/model_20191016_1243022077.uvl` CoreFeatures

### pinned vs SAT: different results

By operation: CoreFeatures 7.
* `dataset_20/uvl/model_20101112_864228137.uvl` CoreFeatures
* `dataset_20/uvl/model_20130307_609838668.uvl` CoreFeatures
* `dataset_20/uvl/model_20140310_1916029542.uvl` CoreFeatures
* `dataset_20/uvl/model_20170405_957299568.uvl` CoreFeatures
* `dataset_20/uvl/model_20171018_1720986032.uvl` CoreFeatures
* `dataset_20/uvl/model_20190824_1440931285.uvl` CoreFeatures
* `dataset_20/uvl/model_20191016_1243022077.uvl` CoreFeatures
