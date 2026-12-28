# Changelog

## [2.8.4](https://github.com/Frikanalen/playout/compare/v2.8.3...v2.8.4) (2026-12-28)


### Bug Fixes

* wake a live source pulled on demand after it stops ([#52](https://github.com/Frikanalen/playout/issues/52)) ([feb56e1](https://github.com/Frikanalen/playout/commit/feb56e1facc69f61ab5b57f4eb59615d146cc42c))

## [2.8.3](https://github.com/Frikanalen/playout/compare/v2.8.2...v2.8.3) (2026-12-27)


### Bug Fixes

* don't stop the next programme when a live slot ends ([#50](https://github.com/Frikanalen/playout/issues/50)) ([33299b8](https://github.com/Frikanalen/playout/commit/33299b8e8e88c3f49f63dd9269a4392e527ad6eb))

## [2.8.2](https://github.com/Frikanalen/playout/compare/v2.8.1...v2.8.2) (2026-12-01)


### Bug Fixes

* clear layers a previous playout left on air after a restart ([#46](https://github.com/Frikanalen/playout/issues/46)) ([01a7567](https://github.com/Frikanalen/playout/commit/01a7567da3af7b22510b9397c08e76f9020adab4))

## [2.8.1](https://github.com/Frikanalen/playout/compare/v2.8.0...v2.8.1) (2026-11-18)


### Bug Fixes

* **scheduler:** reload the schedule every minute, not every 15 ([#47](https://github.com/Frikanalen/playout/issues/47)) ([6adfb76](https://github.com/Frikanalen/playout/commit/6adfb76d2fc5655a5c6da7200f41ec45bfc641d7))

## [2.8.0](https://github.com/Frikanalen/playout/compare/v2.7.0...v2.8.0) (2026-11-17)


### Features

* **live:** move the channel bug clear of a live feed's own graphics ([#42](https://github.com/Frikanalen/playout/issues/42)) ([97f232b](https://github.com/Frikanalen/playout/commit/97f232b43cae9c5772cb0b94dc9f54b869f6eae5))
* **live:** Stortinget's feed airs with DIREKTE under its clock ([#44](https://github.com/Frikanalen/playout/issues/44)) ([12831c7](https://github.com/Frikanalen/playout/commit/12831c7e157e8f00ea458e681e99b4a7d94f9037))


### Bug Fixes

* **chart:** default image tag to v&lt;Chart.Version&gt; ([#45](https://github.com/Frikanalen/playout/issues/45)) ([ea449ec](https://github.com/Frikanalen/playout/commit/ea449ec46bd574366c82b43d463a47a1bf9f81bc))

## [2.7.0](https://github.com/Frikanalen/playout/compare/v2.6.1...v2.7.0) (2026-11-16)


### Features

* air staff graphics such as the infographics from the schedule ([#40](https://github.com/Frikanalen/playout/issues/40)) ([bf5046e](https://github.com/Frikanalen/playout/commit/bf5046e6a542c5df3def4e2397a77b8906579872))

## [2.6.1](https://github.com/Frikanalen/playout/compare/v2.6.0...v2.6.1) (2026-11-16)


### Bug Fixes

* **live:** count SRT readers when watching a live source ([#38](https://github.com/Frikanalen/playout/issues/38)) ([3a8ebfa](https://github.com/Frikanalen/playout/commit/3a8ebfa7ec56c1d1f3d1a0f1a22cfbcc3f435fe9))

## [2.6.0](https://github.com/Frikanalen/playout/compare/v2.5.1...v2.6.0) (2026-11-16)


### Features

* air members' text posters, and catch the API schema up ([#34](https://github.com/Frikanalen/playout/issues/34)) ([e7ea56e](https://github.com/Frikanalen/playout/commit/e7ea56e6d92e9d24ba835837e82ae2f5d4d9ff06))
* fade the channel bug out while a graphic fills the frame ([533893d](https://github.com/Frikanalen/playout/commit/533893dab885a91ad9e79ef92d745e1a6e51b564))
* fade the channel bug out while a graphic fills the frame ([7ad688e](https://github.com/Frikanalen/playout/commit/7ad688e40ebabcf155f308e5ccd3f57963297f48))
* **live:** read live sources over SRT when LIVE_INPUT_URL is srt:// ([#37](https://github.com/Frikanalen/playout/issues/37)) ([2949a92](https://github.com/Frikanalen/playout/commit/2949a922e4f67eafd9d726a9b3ec68bc2b2de0d1))


### Bug Fixes

* keep the channel bug up over a member's text poster ([15890a8](https://github.com/Frikanalen/playout/commit/15890a862ee612b6e29e52240d3dcdad3c84c9b6))
* recover from CasparCG crashes and empty layers, survive unreadable schedule items ([#33](https://github.com/Frikanalen/playout/issues/33)) ([192258f](https://github.com/Frikanalen/playout/commit/192258f9af648257412b62d91bd02ba82f38219b))

## [2.5.1](https://github.com/Frikanalen/playout/compare/v2.5.0...v2.5.1) (2026-11-14)


### Bug Fixes

* accept the hls file variant in schedule items ([#31](https://github.com/Frikanalen/playout/issues/31)) ([1fd5c45](https://github.com/Frikanalen/playout/commit/1fd5c45c2c9f9c41fd7897d4b4bf456b7418d872))

## [2.5.0](https://github.com/Frikanalen/playout/compare/v2.4.0...v2.5.0) (2026-11-11)


### Features

* loop filler music under the graphics ([#29](https://github.com/Frikanalen/playout/issues/29)) ([b0f27c0](https://github.com/Frikanalen/playout/commit/b0f27c0b8482597da96b850ba6f9b2931449d0ef))

## [2.4.0](https://github.com/Frikanalen/playout/compare/v2.3.0...v2.4.0) (2026-11-11)


### Features

* play live airings from the video's live source ([#28](https://github.com/Frikanalen/playout/issues/28)) ([28d164d](https://github.com/Frikanalen/playout/commit/28d164d0ede9779052f336e9c3db4db901632a83))
* show graphics in every gap and a notice for a missing file ([#25](https://github.com/Frikanalen/playout/issues/25)) ([8498e20](https://github.com/Frikanalen/playout/commit/8498e2006ce4379a90232a5d2094a5ce96304e5c))


### Bug Fixes

* show the notice when CasparCG can't play a video ([#27](https://github.com/Frikanalen/playout/issues/27)) ([9de7161](https://github.com/Frikanalen/playout/commit/9de71612d304ce4a40d6b78e1864ee1a6079d352))

## [2.3.0](https://github.com/Frikanalen/playout/compare/v2.2.0...v2.3.0) (2026-11-08)


### Features

* move from frikanalen.no to frikanalen.tv ([#24](https://github.com/Frikanalen/playout/issues/24)) ([58c4d8c](https://github.com/Frikanalen/playout/commit/58c4d8c6e7bb4e83afcaf422f850d57c105948db))
* say DIREKTE in the channel bug while live is on air ([#22](https://github.com/Frikanalen/playout/issues/22)) ([a7f4e1e](https://github.com/Frikanalen/playout/commit/a7f4e1e234f72657ebeae5fc882089c122abfaa4))

## [2.2.0](https://github.com/Frikanalen/playout/compare/v2.1.1...v2.2.0) (2026-10-29)


### Features

* follow schedule changes as they happen ([#21](https://github.com/Frikanalen/playout/issues/21)) ([4d4c300](https://github.com/Frikanalen/playout/commit/4d4c300c173ced6e85854c1d7e98d2a0066ac0c7))
* keep a live slot on air, covering encoder drops with filler ([#20](https://github.com/Frikanalen/playout/issues/20)) ([745cfb7](https://github.com/Frikanalen/playout/commit/745cfb740c6fde3bd8fef045b04ad75528a8a60b))
* play booked live transmissions from MediaMTX ([#19](https://github.com/Frikanalen/playout/issues/19)) ([839dd4f](https://github.com/Frikanalen/playout/commit/839dd4f4c6d9a30923ff8a01141bfb580ab848af))


### Bug Fixes

* **api:** allow XML responses in client generation ([4f46d9f](https://github.com/Frikanalen/playout/commit/4f46d9fe7875c24b7820614126cac0196f114664))

## [2.1.1](https://github.com/Frikanalen/playout/compare/v2.1.0...v2.1.1) (2026-08-31)


### Bug Fixes

* stop double-basing CasparCG media paths ([#16](https://github.com/Frikanalen/playout/issues/16)) ([6b59ec1](https://github.com/Frikanalen/playout/commit/6b59ec1d6c568834c341edd4d9533fa72b93510e))

## [2.1.0](https://github.com/Frikanalen/playout/compare/v2.0.1...v2.1.0) (2026-08-21)


### Features

* **loudness:** normalize playback level from R128 measurements ([#13](https://github.com/Frikanalen/playout/issues/13)) ([7eeec2b](https://github.com/Frikanalen/playout/commit/7eeec2b240dd24587a860b738a9fb39a47f00380))
* use a plain filler loop for gaps under 30 seconds ([#10](https://github.com/Frikanalen/playout/issues/10)) ([799a989](https://github.com/Frikanalen/playout/commit/799a989a9079edd8c81f5f9106819d482cac3579))


### Bug Fixes

* **build:** include generated client runtime dependency ([c5af3f0](https://github.com/Frikanalen/playout/commit/c5af3f063f68aea00247ab8dbb73f76acf408099))
* **build:** ship the generated API client and its deps in the wheel ([324eaf8](https://github.com/Frikanalen/playout/commit/324eaf82a8bf357fee888e297150dc5e51e63231))
* **ci:** build from the checkout, not a Git context ([e1e65ed](https://github.com/Frikanalen/playout/commit/e1e65ed590145222e350a1830f64aeb248d02c28))
* **ci:** let release-please read its config so the chart version tracks releases ([#7](https://github.com/Frikanalen/playout/issues/7)) ([6debe18](https://github.com/Frikanalen/playout/commit/6debe184f032f340c0623087a068de756c45649f))
* **codegen:** emit a flat client tree and wipe stale files first ([fec7b3b](https://github.com/Frikanalen/playout/commit/fec7b3b269aed03a0dacd79b80c355552b0e1b56))
* **docker:** install project with uv pip so local packages land in the image ([7770e05](https://github.com/Frikanalen/playout/commit/7770e058b4277e0bdb1e6fff466fac78d2fcf92e))
* **docker:** reinstall after copying app code to include local packages ([5bd1f6c](https://github.com/Frikanalen/playout/commit/5bd1f6c1af70de3e4a7053ab08f5e6d25aa2f8d8))
* **playout:** make graphics URL configurable ([#15](https://github.com/Frikanalen/playout/issues/15)) ([3c576aa](https://github.com/Frikanalen/playout/commit/3c576aa9c1f2ab4aaef57a4e5c3255fe533c0931))
* **playout:** use mounted media files in production ([#14](https://github.com/Frikanalen/playout/issues/14)) ([ef3f049](https://github.com/Frikanalen/playout/commit/ef3f04986731d23c1d08a6230ca6298631ad4e01))
* **schedule:** stop sending the literal 'today' as a date parameter ([01172d6](https://github.com/Frikanalen/playout/commit/01172d6fa95ef491da5974de2cfe8631414a1c66))

## [2.0.1](https://github.com/Frikanalen/playout/compare/v2.0.0...v2.0.1) (2026-01-10)


### Miscellaneous Chores

* release 2.0.1 ([bced9f2](https://github.com/Frikanalen/playout/commit/bced9f229790a9b9adfc3e12dd15795921f5acda))

## [2.0.0](https://github.com/Frikanalen/playout/compare/v1.0.2...v2.0.0) (2026-01-02)


### ⚠ BREAKING CHANGES

* Remove schedule-service dependency, improve logging ([#4](https://github.com/Frikanalen/playout/issues/4))

### Features

* Remove schedule-service dependency, improve logging ([#4](https://github.com/Frikanalen/playout/issues/4)) ([49807fe](https://github.com/Frikanalen/playout/commit/49807fe5e65cab3951bc5bff94a153ab57996cc2))

## [1.0.2](https://github.com/Frikanalen/playout/compare/v1.0.1...v1.0.2) (2025-12-18)


### Bug Fixes

* explicitly tag in workflow ([1ee60d0](https://github.com/Frikanalen/playout/commit/1ee60d0a43f6df3acae4ccc59848e1863f5ba42e))

## [1.0.1](https://github.com/Frikanalen/playout/compare/v1.0.0...v1.0.1) (2025-12-18)


### Bug Fixes

* GHA: remove redundant "ref" specifier ([742b149](https://github.com/Frikanalen/playout/commit/742b149bba4d9ec5ec3a8806c77348cb40094a44))

## 1.0.0 (2025-12-18)


### Bug Fixes

* Add some release-please files ([2852af0](https://github.com/Frikanalen/playout/commit/2852af037d327317912beadd987af244fc0d44f9))
* grant contents: write to workflow ([893a71b](https://github.com/Frikanalen/playout/commit/893a71b092de9ac7a06754c20481bc6ad50e29ac))


### Miscellaneous Chores

* release 1.0.0 ([877bdb2](https://github.com/Frikanalen/playout/commit/877bdb26cd9faf0c0a0fb06ad20e4ca79477b4ea))
