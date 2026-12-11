# Thirty commits

Thirty real commits, drawn by chance from the archive described in your brief. For each: the project,
its main language, the date, the files changed (change type, path, lines added/removed) and the first
lines of each file's diff (shortened). The message each author wrote is not shown.

## Commit 1

Project: cdrummond/lms-material · language: JavaScript · date: 06.10.2019 08:43:34

- MODIFY `MaterialSkin/HTML/material/html/js/currentcover.js` (+7 −0)

```diff
# MaterialSkin/HTML/material/html/js/currentcover.js
@@ -34,6 +34,13 @@ var lmsCurrentCover = Vue.component('lms-currentcover', {
if (undefined==coverUrl && undefined!=playerStatus.current.coverid && !(""+playerStatus.current.coverid).startsWith("-")) {
coverUrl=resolveImageUrl("/music/"+playerStatus.current.coverid+"/cover.jpg", LMS_CURRENT_IMAGE_SIZE);
}
+ if (undefined==coverUrl && this.$store.state.infoPlugin) {
+ if (playerStatus.current.artist_ids) {
+ coverUrl="/imageproxy/mai/artist/" + playerStatus.current.artist_ids.split(",")[0].trim() + "/image" + LMS_CURRENT_IMAGE_SIZE;
+ } else if (playerStatus.current.artist_id) {
+ coverUrl="/ima
```

## Commit 2

Project: frankaemika/franka_ros · language: C++ · date: 31.08.2017 13:27:07

- MODIFY `franka_example_controllers/cfg/compliance_param.cfg` (+2 −2)
- MODIFY `franka_example_controllers/include/franka_example_controllers/cartesian_impedance_example_controller.h` (+8 −1)
- MODIFY `franka_example_controllers/launch/cartesian_impedance_example_controller.launch` (+1 −0)
- ADD `franka_example_controllers/launch/scripts/interactive_marker.py` (+117 −0)
- MODIFY `franka_example_controllers/src/cartesian_impedance_example_controller.cpp` (+38 −25)

```diff
# franka_example_controllers/cfg/compliance_param.cfg
@@ -6,8 +6,8 @@ from dynamic_reconfigure.parameter_generator_catkin import *
gen = ParameterGenerator()
gen.add("translational_stiffness", double_t, 0, "translational stiffness", 50, 0, 1000)
-gen.add("rotational_stiffness", double_t, 0, "rotational stiffness", 1, 0, 10)
+gen.add("rotational_stiffness", double_t, 0, "rotational stiffness", 1, 0, 500)
gen.add("translational_damping", double_t, 0, "translational damping", 14, 0, 500)
-gen.add("rotational_damping", double_t, 0, "rotational damping", 2, 0, 10)
+gen.add("rotational_damping", double_t, 0, "rotational damping", 2, 0, 20)
exit(gen.gen
```
```diff
# franka_example_controllers/include/franka_example_controllers/cartesian_impedance_example_controller.h
#include <franka_example_controllers/compliance_paramConfig.h>
#include <boost/scoped_ptr.hpp>
+#include <geometry_msgs/PoseStamped.h>
+
namespace franka_example_controllers {
class CartesianImpedanceExampleController : public controller_interface::MultiInterfaceController<
@@ -33,6 +35,8 @@ class CartesianImpedanceExampleController : public controller_interface::MultiIn
void update(const ros::Time&, const ros::Duration& period);
private:
+ std::string arm_id_;
+ ros::NodeHandle node_handle_;
std::unique_ptr<franka_hw::FrankaStateHandle> state_handle_;
std::unique_ptr<franka_hw::FrankaModelHan
```
```diff
# franka_example_controllers/launch/cartesian_impedance_example_controller.launch
<rosparam command="load" file="$(find franka_example_controllers)/config/franka_example_controllers.yaml" />
<node name="controller_spawner" pkg="controller_manager" type="spawner" respawn="false" output="screen" args="cartesian_impedance_example_controller --shutdown-timeout 2"/>
<node pkg="rviz" type="rviz" output="screen" name="rviz" args="-d $(find franka_description)/rviz/franka_description.rviz"/>
+ <node name="interactive_target" pkg="franka_emika_example_controllers" type="launch/scripts/interactive_target.py" required="true" output="screen" />
</group>
</launch>

```
```diff
# franka_example_controllers/launch/scripts/interactive_marker.py
+#!/usr/bin/python
+
+
```
(diffs of 1 further files not shown)

## Commit 3

Project: rqlite/rqlite · language: Go · date: 27.12.2020 18:20:05

- MODIFY `CHANGELOG.md` (+5 −3)
- MODIFY `go.mod` (+1 −0)
- MODIFY `go.sum` (+2 −0)
- MODIFY `http/service.go` (+4 −2)
- MODIFY `http/service_test.go` (+62 −0)

```diff
# CHANGELOG.md
-## 5.7.1 (unreleased)
+## 5.8.0 (unreleased)
+
+### New features
+- [PR #716](https://github.com/rqlite/rqlite/pull/716): Support HTTP/2 protocol over TLS. Fixes [issue #516](https://github.com/rqlite/rqlite/issues/516).
+
### Implementation changes and bug fixes
- [PR #711](https://github.com/rqlite/rqlite/pull/711), [PR# 712](https://github.com/rqlite/rqlite/pull/712): Ignore join addresses if node already part of cluster. Fixes [issue #710](https://github.com/rqlite/rqlite/issues/710).
- [PR #715](https://github.com/rqlite/rqlite/pull/715): Compress SQLite database in Raft snapshot.

```
```diff
# go.mod
@@ -18,6 +18,7 @@ require (
github.com/mkideal/cli v0.2.3
github.com/mkideal/pkg v0.1.2
golang.org/x/crypto v0.0.0-20201221181555-eec23a3978ad
+ golang.org/x/net v0.0.0-20200707034311-ab3426394381
golang.org/x/sys v0.0.0-20201223074533-0d417f636930 // indirect
golang.org/x/term v0.0.0-20201210144234-2321bbc49cbf // indirect
google.golang.org/protobuf v1.25.0

```
```diff
# go.sum
@@ -233,6 +233,7 @@ golang.org/x/net v0.0.0-20190213061140-3a22650c66bd/go.mod h1:mL1N/T3taQHkDXs73r
golang.org/x/net v0.0.0-20190311183353-d8887717615a/go.mod h1:t9HGtf8HONx5eT2rtn7q6eTqICYqUVnKs3thJo3Qplg=
golang.org/x/net v0.0.0-20190404232315-eb5bcb51f2a3/go.mod h1:t9HGtf8HONx5eT2rtn7q6eTqICYqUVnKs3thJo3Qplg=
golang.org/x/net v0.0.0-20190613194153-d28f0bde5980/go.mod h1:z5CRVTTTmAJ677TzLLGU+0bjPO0LkuOLi4/5GtJWs/s=
+golang.org/x/net v0.0.0-20200707034311-ab3426394381 h1:VXak5I6aEWmAXeQjA+QSZzlgNrpq9mjcfDemuexIKsU=
golang.org/x/net v0.0.0-20200707034311-ab3426394381/go.mod h1:/O7V0waA8r7cgGh
```
```diff
# http/service.go
@@ -221,7 +221,7 @@ func (s *Service) Start() error {
s.logger.Println("HTTP service Serve() returned:", err.Error())
}
}()
- s.logger.Println("service listening on", s.addr)
+ s.logger.Println("service listening on", s.Addr())
return nil
}
@@ -
```
(diffs of 1 further files not shown)

## Commit 4

Project: pkumod/gstore · language: C++ · date: 23.06.2021 21:09:58

- MODIFY `Query/GeneralEvaluation.cpp` (+33 −28)
- MODIFY `Query/TempResult.cpp` (+7 −2)
- MODIFY `Query/TempResult.h` (+4 −0)

```diff
# Query/GeneralEvaluation.cpp
@@ -325,6 +325,9 @@ TempResultSet* GeneralEvaluation::queryEvaluation(int dep)
printf("||not well-designed at dep = %d||\n", dep);
printf("=================================\n");
group_pattern = rewriting_evaluation_stack[dep].group_pattern;
+ // group_pattern.print(0);
+ // rewriting_evaluation_stack[dep].group_pattern.print(0);
+ // this->query_tree.getGroupPattern().print(0);
}
else if (well_designed == 1) // Well-designed, rewriting-based evaluation
{
@@ -360,19 +363,18 @@ TempResultSet* GeneralEvaluation::queryEvaluation(int dep)
for (int i = 0; i < (int)group_pattern.sub_group_pattern.siz
```
```diff
# Query/TempResult.cpp
@@ -244,6 +244,7 @@ void TempResult::doJoin(TempResult &x, TempResult &r)
}
}
}
+ // If x.result.empty(), do nothing
}
void TempResult::doUnion(TempResult &r)
@@ -1304,8 +1305,10 @@ void TempResultSet::doJoin(TempResultSet &x, TempResultSet &r, StringIndex *stri
{
long tv_begin = Util::get_cur_time();
- if (this->results.empty() || x.results.empty())
+ // if (this->results.empty() || x.results.empty())
+ if (this->results.empty() && this->initial)
{
+ this->initial = false;
this->doUnion(x, r);
return;
}
@@ -1364,8 +1367,10 @@ void TempResultSet::doOptional(TempResultSet &x, TempResultSet &r, 
```
```diff
# Query/TempResult.h
@@ -59,6 +59,10 @@ class TempResultSet
{
public:
std::vector<TempResult> results;
+ bool initial; // If true -- has never been filled, any result will overwrite it
+ // If false -- has been filled by some executed query, even if empty,
+ // will join normally
+ TempResultSet() { initial = true; }
void release();

```

## Commit 5

Project: harmonyland/harmony · language: TypeScript · date: 17.05.2021 14:01:48

- MODIFY `src/commands/client.ts` (+1 −0)
- MODIFY `src/commands/command.ts` (+23 −7)
- MODIFY `test/subcmd.ts` (+42 −2)

```diff
# src/commands/client.ts
@@ -240,6 +240,7 @@ export class CommandClient extends Client implements CommandClientOptions {
client: this,
name: parsed.name,
prefix,
+ rawArgs: parsed.args,
args: parseArgs(command.args, parsed.args),
argString: parsed.argString,
message: msg,

```
```diff
# src/commands/command.ts
@@ -23,6 +23,8 @@ export interface CommandContext {
command: Command
/** Name of Command which was used */
name: string
+ /** Array of Raw Arguments used with Command */
+ rawArgs: string[]
/** Array of Arguments used with Command */
args: Record<string, unknown> | null
/** Complete Raw String of Arguments */
@@ -98,6 +100,8 @@ export class Command implements CommandOptions {
ownerOnly?: boolean
subCommands?: Command[]
+ declare readonly _decoratedSubCommands?: Command[]
+
/** Method called when the command errors */
onError(ctx: CommandContext, error: Error): any {}
@@ -122,14 +126,24 @@ expo
```
```diff
# test/subcmd.ts
@@ -7,14 +7,54 @@ const client = new discord.CommandClient({
intents: ['GUILDS', 'GUILD_MESSAGES']
})
+class Test extends discord.Command {
+ name = 'test'
+
+ execute(ctx: discord.CommandContext): void {
+ ctx.message.reply(
+ `Test Command 1.\nArgs: ${ctx.rawArgs.join(', ')}\nArgString: ${
+ ctx.argString
+ }`
+ )
+ }
+
+ @discord.subcommand()
+ sub(ctx: discord.CommandContext): void {
+ ctx.message.reply(
+ `Test Sub Command.\nArgs: ${ctx.rawArgs.join(', ')}\nArgString: ${
+ ctx.argString
+ }`
+ )
+ }
+}
+
```

## Commit 6

Project: feross/simple-peer · language: JavaScript · date: 29.07.2019 21:55:23

- MODIFY `index.js` (+1 −1)

```diff
# index.js
@@ -237,7 +237,7 @@ Peer.prototype._addIceCandidate = function (candidate) {
var self = this
var iceCandidateObj = new self._wrtc.RTCIceCandidate(candidate)
self._pc.addIceCandidate(iceCandidateObj).catch(function (err) {
- if (!candidate.candidate || candidate.candidate.endsWith('.local') !== -1) {
+ if (!candidate.candidate || candidate.candidate.endsWith('.local')) {
warn('Ignoring unsupported ICE candidate.')
} else {
self.destroy(makeError(err, 'ERR_ADD_ICE_CANDIDATE'))

```

## Commit 7

Project: bazelbuild/bazel · language: Java · date: 06.05.2020 03:00:50

- MODIFY `tools/distributions/debian/deps.bzl` (+9 −0)
- MODIFY `tools/distributions/distribution_rules.bzl` (+15 −0)

```diff
# tools/distributions/debian/deps.bzl
def debian_deps():
debian_java_deps()
+ debian_cc_deps()
def debian_java_deps():
# An external repository for providing Debian system installed java libraries.
@@ -24,3 +25,11 @@ def debian_java_deps():
path = "/usr/share/java",
build_file = "//tools/distributions/debian:debian_java.BUILD",
)
+
+def debian_cc_deps():
+ # An external repository for providing Debian system installed java libraries.
+ native.new_local_repository(
+ name = "debian_cc_deps",
+ path = "/usr/lib",
+ build_file = "//tools/distributions/debian:debian_cc.BUILD",
+ )

```
```diff
# tools/distributions/distribution_rules.bzl
@@ -28,3 +28,18 @@ def distrib_java_import(name, visibility = None, enable_distributions = [], **kw
conditions["//src/conditions:debian_build"] = "@debian_java_deps//:" + name
native.alias(name = name, actual = select(conditions), visibility = visibility)
+
+def distrib_cc_library(name, visibility = None, enable_distributions = [], **kwargs):
+ """A macro for cc_library rule to support distributions build (eg. Debian)"""
+ checked_in_name = name + "_checked_in"
+
+ native.cc_library(name = checked_in_name, visibility = visibility, **kwargs)
+
+ conditions = {
+ "//conditions:default": ":" + ch
```

## Commit 8

Project: openforis/sepal · language: JavaScript · date: 13.12.2018 14:57:57

- MODIFY `modules/gui/frontend/package.json` (+1 −1)
- ADD `modules/gui/frontend/src/setupProxy.js` (+3 −0)

```diff
# modules/gui/frontend/package.json
"google-maps": "3.3.0",
"hammerjs": "2.0.8",
"history": "4.7.2",
+ "http-proxy-middleware": "^0.19.1",
"jszip": "^3.1.5",
"jw-react-pagination": "^1.0.7",
"lodash": "4.17.11",
"react-app-rewired": "1.6.2",
"redux-devtools-extension": "2.13.6"
},
- "proxy": "https://localhost:8002",
"browserslist": [
">0.2%",
"not dead",

```
```diff
# modules/gui/frontend/src/setupProxy.js
+const proxy = require('http-proxy-middleware')
+
+module.exports = app => app.use(proxy('/api', {target: 'http://localhost:8001/'}))

```

## Commit 9

Project: teradata/kylo · language: Java · date: 23.02.2018 16:45:25

- MODIFY `samples/plugins/example-module/example-module-ui/README.md` (+36 −2)
- ADD `samples/plugins/example-module/example-module-ui/src/main/resources/static/js/plugin/example-module/ExampleFeedLinkModuleController.js` (+16 −0)
- ADD `samples/plugins/example-module/example-module-ui/src/main/resources/static/js/plugin/example-module/ExampleTemplateLinkModuleController.js` (+15 −0)
- ADD `samples/plugins/example-module/example-module-ui/src/main/resources/static/js/plugin/example-module/example-feed-module.html` (+40 −0)
- MODIFY `samples/plugins/example-module/example-module-ui/src/main/resources/static/js/plugin/example-module/example-module-definition.json` (+27 −1)
- ADD `samples/plugins/example-module/example-module-ui/src/main/resources/static/js/plugin/example-module/example-template-module.html` (+49 −0)
- MODIFY `samples/plugins/example-module/example-module-ui/src/main/resources/static/js/plugin/example-module/module-require.js` (+3 −1)
- MODIFY `samples/plugins/example-module/example-module-ui/src/main/resources/static/js/plugin/example-module/module.js` (+50 −0)
- ADD `ui/ui-api/src/main/java/com/thinkbiganalytics/ui/api/module/EntityNavigationLink.java` (+29 −0)
- MODIFY `ui/ui-app/src/main/resources/static/js/feed-mgr/feeds/edit-feed/FeedDetailsController.js` (+10 −2)
- MODIFY `ui/ui-app/src/main/resources/static/js/feed-mgr/feeds/edit-feed/feed-details.html` (+3 −2)
- MODIFY `ui/ui-app/src/main/resources/static/js/feed-mgr/templates/template-stepper/select-template/select-template.html` (+1 −0)
- MODIFY `ui/ui-app/src/main/resources/static/js/feed-mgr/templates/template-stepper/select-template/select-template.js` (+17 −4)
- MODIFY `ui/ui-app/src/main/resources/static/js/services/AngularModuleExtensionService.js` (+32 −0)
- MODIFY `ui/ui-controller/src/main/java/com/thinkbiganalytics/ui/module/DefaultAngularModule.java` (+24 −1)
- ADD `ui/ui-controller/src/main/java/com/thinkbiganalytics/ui/module/DefaultEntityNavigationLink.java` (+52 −0)

```diff
# samples/plugins/example-module/example-module-ui/README.md
@@ -34,7 +34,15 @@ Kylo allows you to code your own custom angular modules to create custom pages
}
]
}
- ]
+ ],
+ "feedNavigation": [{
+ "linkText":"String - Name of the Link to appear on the Feed Details Screen",
+ "sref":"String the name of the 'state' for the link"
+ }],
+ "templateNavigation": [{
+ "linkText":"String - Name of the Link to appear on the Template Details Screen",
+ "sref":"String the name of the 'state' for the link"
+ }]
}
```
@@ -52,6 +60,24 @@ An example JSON file is here:
"params": {
"name": null
}
+ },
+ {
+ "state": "exampleFeedModule",
+ "url": "/exampleFeedModule/:f
```
```diff
# samples/plugins/example-module/example-module-ui/src/main/resources/static/js/plugin/example-module/ExampleFeedLinkModuleController.js
+define(['angular', 'plugin/example-module/module-name'], function (angular, moduleName) {
+
+ var controller = function($transition$,$http,$interval,$timeout){
+ var self = this;
+
+ this.feedId = $transition$.params().feedId;
+ this.feedName = $transition$.params().feedName;
+ this.model = $transition$.params().model;
+
+ };
+
+
+
+ angular.module(moduleName).controller('ExampleFeedLinkModuleController',['$transition$','$http','$interval','$timeout',controller]);
+
+});

```
```diff
# samples/plugins/example-module/example-module-ui/src/main/resources/static/js/plugin/example-module/ExampleTemplateLinkModuleController.js
+define(['angular', 'plugin/example-module/module-name'], function (angular, moduleName) {
+
+ var controller = function($transition$,$http,$interval,$timeout){
+ var self = this;
+
+ this.templateId = $transition$.params().templateId;
+ this.templateName = $transition$.params().templateName;
+ this.model = $transition$.params().model;
+ };
+
+
+
+ angular.module(moduleName).controller('ExampleTemplateLinkModuleController',['$transition$','$http','$interval','$timeout',controller]);
+
+});

```
```diff
# samples/plugins/example-module/example-module-ui/src/main/resources/static/js/plugin/example-module/example-feed-module.html
+<div layout="row" layout-align="center start">
+
+ <card-layout body-css="md-padding" style="max-width:980px;width:980px;" flex="initial">
+
+ <header-section>
+ <div layout="row" layout-align="space-between-center" flex>
+ <di
```
(diffs of 12 further files not shown)

## Commit 10

Project: cocotb/cocotb · language: Python · date: 21.02.2019 17:50:59

- MODIFY `tests/test_cases/issue_134/test_integers.py` (+0 −1)

```diff
# tests/test_cases/issue_134/test_integers.py
@@ -10,7 +10,6 @@ from cocotb.binary import BinaryValue
@cocotb.test(expect_error=cocotb.SIM_NAME in ["Icarus Verilog"])
<email>()
def test_integer(dut):
"""
Test access to integers

```

## Commit 11

Project: atom/atom · language: JavaScript · date: 11.04.2017 16:25:02

- MODIFY `src/text-editor-component.js` (+3 −0)

```diff
# src/text-editor-component.js
@@ -2723,6 +2723,7 @@ class LinesTileComponent {
if (oldProps.top !== newProps.top) return true
if (oldProps.height !== newProps.height) return true
if (oldProps.width !== newProps.width) return true
+ if (oldProps.lineHeight !== newProps.lineHeight) return true
if (!arraysEqual(oldProps.screenLines, newProps.screenLines)) return true
if (!arraysEqual(oldProps.lineDecorations, newProps.lineDecorations)) return true
@@ -2737,7 +2738,9 @@ class LinesTileComponent {
const newHighlight = newProps.highlightDecorations[i]
if (oldHighlight.className !== newHighlight.className) return true
if (newHigh
```

## Commit 12

Project: gradle/gradle · language: Groovy · date: 29.03.2022 12:26:22

- MODIFY `subprojects/code-quality/src/main/groovy/org/gradle/api/plugins/quality/CheckstylePlugin.java` (+1 −1)

```diff
# subprojects/code-quality/src/main/groovy/org/gradle/api/plugins/quality/CheckstylePlugin.java
*/
public class CheckstylePlugin extends AbstractCodeQualityPlugin<Checkstyle> {
- public static final String DEFAULT_CHECKSTYLE_VERSION = "8.37";
+ public static final String DEFAULT_CHECKSTYLE_VERSION = "8.45.1";
private static final String CONFIG_DIR_NAME = "config/checkstyle";
private CheckstyleExtension extension;

```

## Commit 13

Project: knative/test-infra · language: Go · date: 22.03.2019 15:26:47

- MODIFY `ci/prow/config.yaml` (+16 −14)
- MODIFY `ci/prow/config_knative.yaml` (+2 −5)

```diff
# ci/prow/config.yaml
@@ -968,16 +968,24 @@ presubmits:
- "--" # end kubernetes_execute_bazel flags (consider following flags as text)
- "./test/presubmit-tests.sh"
- "--integration-tests"
+ securityContext:
+ privileged: true
volumeMounts:
+ - name: docker-graph
+ mountPath: /docker-graph
- name: test-account
mountPath: /etc/test-account
readOnly: true
env:
+ - name: DOCKER_IN_DOCKER_ENABLED
+ value: "true"
- name: GOOGLE_APPLICATION_CREDENTIALS
value: /etc/test-account/service-account.json
- name: E2E_CLUSTER_REGION
value: us-central1
volumes:
+ - name: docker-graph
+ emptyDir: {}
- name: test-account
secret:
```
```diff
# ci/prow/config_knative.yaml
@@ -69,6 +69,7 @@ presubmits:
- build-tests: true
- unit-tests: true
- integration-tests: true
+ needs-dind: true
- go-coverage: true
go-coverage-threshold: 50
@@ -146,6 +147,7 @@ periodics:
knative/docs:
- continuous: true
+ needs-dind: true
cron: "50 * * * *" # Run every hour and 50 minutes
knative/eventing:

```

## Commit 14

Project: xaynetwork/xaynet · language: Rust · date: 07.10.2020 11:07:51

- MODIFY `.github/workflows/rust.yml` (+1 −3)

```diff
# .github/workflows/rust.yml
@@ -191,7 +191,7 @@ jobs:
- name: Run cargo-tarpaulin
uses: actions-rs/<email>
with:
- args: '--manifest-path rust/Cargo.toml --all-features --force-clean --lib --ignore-tests --exclude-files src/vendor/*'
+ args: '--manifest-path rust/Cargo.toml --all-features --force-clean --lib --ignore-tests'
- name: Stop docker-compose
working-directory: ./docker

```

## Commit 15

Project: carbon-design-system/carbon · language: JavaScript · date: 08.05.2018 09:25:58

- MODIFY `src/components/data-table-v2/_data-table-v2-action.scss` (+0 −6)
- MODIFY `src/components/data-table-v2/data-table-v2--pagination.html` (+7 −4)
- MODIFY `src/components/data-table-v2/data-table-v2-expandable.html` (+7 −4)
- MODIFY `src/components/data-table-v2/data-table-v2.html` (+7 −4)

```diff
# src/components/data-table-v2/_data-table-v2-action.scss
outline: 0;
}
}
-
- .#{$prefix}--search-close {
- height: 10px;
- width: 10px;
- top: calc(50% - 5px);
- }
}
.#{$prefix}--toolbar-content {

```
```diff
# src/components/data-table-v2/data-table-v2--pagination.html
<path d="M6 2c2.2 0 4 1.8 4 4s-1.8 4-4 4-4-1.8-4-4 1.8-4 4-4zm0-2C2.7 0 0 2.7 0 6s2.7 6 6 6 6-2.7 6-6-2.7-6-6-6zM16 13.8L13.8 16l-3.6-3.6 2.2-2.2z"></path>
<path d="M16 13.8L13.8 16l-3.6-3.6 2.2-2.2z"></path>
</svg>
- <label id="search-input-label-10" class="bx--label" for="search__input-10">Filter table</label>
- <input class="bx--search-input" type="text" id="search__input-10" role="search" placeholder="Filter table" aria-labelledby="search-input-label-10">
- <svg class="bx--search-close bx--search-close--hidden" width="10" height="10" viewBox="0 0 10 10" fill-rule="evenodd">
- <path d="M9.8
```
```diff
# src/components/data-table-v2/data-table-v2-expandable.html
<path d="M6 2c2.2 0 4 1.8 4 4s-1.8 4-4 4-4-1.8-4-4 1.8-4 4-4zm0-2C2.7 0 0 2.7 0 6s2.7 6 6 6 6-2.7 6-6-2.7-6-6-6zM16 13.8L13.8 16l-3.6-3.6 2.2-2.2z"></path>
<path d="M16 13.8L13.8 16l-3.6-3.6 2.2-2.2z"></path>
</svg>
- <label id="search-input-label-10" class="bx--label" for="search__input-10">Search</label>
- <input class="bx--search-input" type="text" id="search__input-10" role="search" placeholder="Search" aria-labelledby="search-input-label-10">
- <svg class="bx--search-close bx--search-close--hidden" width="10" height="10" viewBox="0 0 10 10" fill-rule="evenodd">
- <path d="M9.8 8.6L8.4 10 
```
```diff
# src/components/data-table-v2/data-table-v2.html
<path d="M6 2c2.2 0 4 1.8 4 4s-1.8 4-4 4-4-1.8-4-4 1.8-4 4-4zm0-2C2.7 0 0 2.7 0 6s2.7 6 6 6 6-2.7 6-6-2.7-6-6-6zM16 13.8L13.8 16l-3.6-3.6 2.2-2.2z"></path>
<path d="M16 13.8L13.8 16l-3.6-3.6 2.2-2.2z"></path>
</svg>
- <label id="search-input-label-10" class="bx--label" for="search__input-10">Filter table</label>
- <input class="bx--search-input" type="text" id="search__input-10" role="search" placeholder="Filter table" aria-labelledby="search-input-label-1
```

## Commit 16

Project: mrdoob/three.js · language: JavaScript · date: 25.09.2020 11:01:11

- MODIFY `utils/build/rollup.config.js` (+1 −32)

```diff
# utils/build/rollup.config.js
@@ -235,44 +235,13 @@ function glsl() {
function babelCleanup() {
- const wrappedClass = /(var\s*(\w+) = \/\*#__PURE__\*\/function \((\w+)?\) {\s*).*(return \2;\s*}\((\w+)?\);)/gs;
- const inheritsLoose = /_inheritsLoose\((\w+), (\w+)\);\n/;
-
const doubleSpaces = / {2}/g;
- const danglingTabs = /(^\t+$\n)|(\n^\t+$)/gm;
- const commentOutside = /function (\w+)?\(\)\s*\/\*(.*)\*\/\s*{/g;
-
- function unwrap( match, wrapperStart, klass, _parentClass, wrapperEnd, parentClass ) {
-
- return match
- .replace( wrapperStart, '' )
- .replace( inheritsLoose, '' )
- .replace( wrapperEnd, '' )
- .replace
```

## Commit 17

Project: friendsofphp/proxy-manager-lts · language: PHP · date: 26.08.2018 16:33:16

- MODIFY `.travis.yml` (+0 −5)
- MODIFY `phpstan.neon` (+6 −3)
- DELETE `phpstan.tests.neon` (+0 −12)

```diff
# .travis.yml
@@ -32,7 +32,6 @@ script:
- php examples/virtual-proxy.php
- ./vendor/bin/phpcs --standard=PSR2 ./src/ ./tests/
- ./vendor/bin/phpstan analyse
- - ./vendor/bin/phpstan analyse -c phpstan.tests.neon
- ./vendor/bin/infection -vvv --test-framework-options='--testsuite=unit' --min-msi=99 --min-covered-msi=100
matrix:

```
```diff
# phpstan.neon
@@ -2,8 +2,14 @@ parameters:
level: 7
paths:
- src
+ - tests/language-feature-scripts
+ - tests/ProxyManagerBench
+ - tests/ProxyManagerTest
ignoreErrors:
# We only mock this dependency, and never really require it:
- '#Zend\\Server\\Client#'
# https://github.com/Ocramius/ProxyManager/issues/363:
- '#::generate\(\) invoked with#'
+
+includes:
+ - vendor/phpstan/phpstan-phpunit/extension.neon

```
```diff
# phpstan.tests.neon
-parameters:
- level: 7
- paths:
- - tests/language-feature-scripts
- - tests/ProxyManagerBench
- - tests/ProxyManagerTest
- ignoreErrors:
- # We only mock this dependency, and never really require it:
- - '#Zend\\Server\\Client#'
-
-includes:
- - vendor/phpstan/phpstan-phpunit/extension.neon

```

## Commit 18

Project: colorlibhq/adminlte · language: JavaScript · date: 27.02.2021 12:10:43

- MODIFY `build/js/ExpandableTable.js` (+5 −5)

```diff
# build/js/ExpandableTable.js
@@ -21,7 +21,7 @@ const EVENT_EXPANDED = `expanded${EVENT_KEY}`
const EVENT_COLLAPSED = `collapsed${EVENT_KEY}`
const SELECTOR_TABLE = '.expandable-table'
-const SELECTOR_BODY = '.expandable-body'
+const SELECTOR_EXPANDABLE_BODY = '.expandable-body'
const SELECTOR_DATA_TOGGLE = '[data-widget="expandable-table"]'
const SELECTOR_ARIA_ATTR = 'aria-expanded'
@@ -40,7 +40,7 @@ class ExpandableTable {
init() {
$(SELECTOR_DATA_TOGGLE).each((_, $header) => {
const $type = $($header).attr(SELECTOR_ARIA_ATTR)
- const $body = $($header).next(SELECTOR_BODY).children().first().children()
+ const $body = $(
```

## Commit 19

Project: mongodb-js/mongosh · language: TypeScript · date: 28.02.2020 14:56:35

- MODIFY `packages/browser-repl/src/components/shell-output-line.spec.tsx` (+10 −0)
- MODIFY `packages/browser-repl/src/components/shell-output-line.tsx` (+13 −3)
- MODIFY `packages/browser-repl/src/interpreter/preprocessor/inject-last-expression-callback.spec.ts` (+11 −1)
- MODIFY `packages/browser-repl/src/interpreter/preprocessor/inject-last-expression-callback.ts` (+15 −3)

```diff
# packages/browser-repl/src/components/shell-output-line.spec.tsx
@@ -37,6 +37,16 @@ describe('<ShellOutputLine />', () => {
expect(wrapper.find(SimpleTypeOutput)).to.have.lengthOf(1);
});
+ it('renders function', () => {
+ const wrapper = shallow(<ShellOutputLine entry={{type: 'output', value: (x): any => x}} />);
+ expect(wrapper.find(SimpleTypeOutput)).to.have.lengthOf(1);
+ });
+
+ it('renders class', () => {
+ const wrapper = shallow(<ShellOutputLine entry={{type: 'output', value: class C {}}} />);
+ expect(wrapper.find(SimpleTypeOutput)).to.have.lengthOf(1);
+ });
+
it('renders Help', () => {
const wrapper = shallow(<ShellOutputLine entry={{
type: 'out
```
```diff
# packages/browser-repl/src/components/shell-output-line.tsx
@@ -43,8 +43,7 @@ export class ShellOutputLine extends Component<ShellOutputLineProps> {
return <pre>{value}</pre>;
}
- // any primitive type including 'null' and 'undefined'
- if (value !== Object(value)) {
+ if (this.isPrimitiveOrFunction(value)) {
return <SimpleTypeOutput value={value} />;
}
@@ -60,13 +59,24 @@ export class ShellOutputLine extends Component<ShellOutputLineProps> {
return <CursorIterationResultOutput value={value} />;
}
- if (typeof value.message === 'string' && typeof value.stack === 'string') {
+ if (this.isError(value)) {
return <ErrorOutput value={value} />;
}
return <Ob
```
```diff
# packages/browser-repl/src/interpreter/preprocessor/inject-last-expression-callback.spec.ts
@@ -16,11 +16,21 @@ describe('injectLastExpressionCallback', () => {
.to.equal('mongodbEvalCapture(5);');
});
- it('captures functions', () => {
+ it('captures function calls', () => {
expect(testInjectLastExpressionCallback('f()'))
.to.equal('mongodbEvalCapture(f());');
});
+ it('captures function declarations', () => {
+ expect(testInjectLastExpressionCallback('function f() {}'))
+ .to.equal('function f() {}\n\nmongodbEvalCapture(f);');
+ });
+
+ it('captures class declarations', () => {
+ expect(testInjectLastExpressionCallback('class C {}'))
+ .to.equal('class C {}\n\nmongodbEvalCapture(C)
```

## Commit 20

Project: altair-viz/altair · language: Python · date: 23.07.2019 21:45:22

- MODIFY `altair/utils/schemapi.py` (+35 −29)
- MODIFY `tools/schemapi/schemapi.py` (+35 −29)

```diff
# altair/utils/schemapi.py
@@ -369,8 +369,7 @@ class SchemaBase(object):
if _wrapper_classes is None:
_wrapper_classes = cls._default_wrapper_classes()
converter = _FromDict(_wrapper_classes)
- return converter.from_dict(constructor=cls, root=cls,
- schema=cls._schema, dct=dct)
+ return converter.from_dict(dct, cls)
@classmethod
def from_json(cls, json_string, validate=True, **kwargs):
@@ -487,28 +486,36 @@ class _FromDict(object):
else:
raise ValueError("Must have 0 or 1 positional argument.")
- def _get_constructor(self, schema):
- # TODO: do something more than simply selecting the last match?
- hash_ = self.hash_sch
```
```diff
# tools/schemapi/schemapi.py
@@ -365,8 +365,7 @@ class SchemaBase(object):
if _wrapper_classes is None:
_wrapper_classes = cls._default_wrapper_classes()
converter = _FromDict(_wrapper_classes)
- return converter.from_dict(constructor=cls, root=cls,
- schema=cls._schema, dct=dct)
+ return converter.from_dict(dct, cls)
@classmethod
def from_json(cls, json_string, validate=True, **kwargs):
@@ -483,28 +482,36 @@ class _FromDict(object):
else:
raise ValueError("Must have 0 or 1 positional argument.")
- def _get_constructor(self, schema):
- # TODO: do something more than simply selecting the last match?
- hash_ = self.hash_sch
```

## Commit 21

Project: flintlang/flint · language: Swift · date: 12.02.2019 15:44:53

- ADD `examples/valid/MajorityWithdraw.flint` (+52 −0)
- ADD `examples/valid/WesternUnion.flint` (+41 −0)
- MODIFY `examples/valid/verifyAsserts.flint` (+0 −29)
- ADD `examples/valid/verifyInconsistentAssumptions.flint` (+9 −0)
- ADD `examples/valid/verifyPrePostConditions.flint` (+40 −0)

```diff
# examples/valid/MajorityWithdraw.flint
+contract MajorityWithdraw (Preparing, Voting, Completed) {
+ var amount: Wei = Wei(0)
+
+ var participants: [Address] = []
+ var numParticipants: Int = 0
+ var participantVotes: [Address: Bool] = [:]
+
+ let leader: Address
+}
+
+MajorityWithdraw @(any) :: (any) {
+ public init(leader: Address) {
+ self.leader = leader
+ become Preparing
+ }
+}
+
+MajorityWithdraw @(Preparing) :: (leader) {
+ public mutating func addParticipant(participant: Address) {
+ participants[numParticipants] = participant
+ numParticipants += 1
+ }
+
+ public mutating func openVoting() {
```
```diff
# examples/valid/WesternUnion.flint
+contract WesternUnion {
+ // only manager can add customers
+ let manager: Address
+
+ var customers: [Address] = []
+ var numCustomers: Int = 0
+
+ //only customers can withdraw money from bank
+
+ // customer can only withdraw the amount of money in their account
+ // customer cannot withdraw more money than is in their account
+ var accounts: [Address: Wei] = [:]
+}
+
+
+WesternUnion :: (any) {
+ public init(manager: Address) {
+ self.manager = manager
+ }
+}
+
+WesternUnion :: (manager) {
+ public mutating func addCustomer(customer: Address) {
+ customers[numCustomers] = customer
```
```diff
# examples/valid/verifyAsserts.flint
contract VerifyAsserts {
- let ten: Int = 10
-
- invariant (10 == 10)
- invariant (ten == 10)
}
VerifyAsserts :: (any) {
@@ -19,10 +15,7 @@ VerifyAsserts :: (any) {
}
func testAssert2(ten: Int)
- pre(ten == 5)
- pre(self.ten == 10)
{
- assert (self.ten != ten)
assert (1 == 1)
}
@@ -39,26 +32,4 @@ VerifyAsserts :: (any) {
{
assert (j == 0)
}
-
- func testPreConditions()
- pre (1 == 1)
- {
```
```diff
# examples/valid/verifyInconsistentAssumptions.flint
+contract InconsistentAssumptions {
+ // TODO: Inconsistent axioms
+ // TODO: Inconsistent pre conditions
+ // TODO: Inconsistent invariants conditions
+}
+
+InconsistentAssumptions :: (any) {
+ public init() {}
+}

```
(diffs of 1 further files not shown)

## Commit 22

Project: sitespeedio/browsertime · language: JavaScript · date: 16.06.2018 20:54:27

- MODIFY `CHANGELOG.md` (+5 −0)

```diff
# CHANGELOG.md
# Browsertime changelog
+
+## UNRELEASED
+### Fixed
+* Upgraded to Geckodriver 0.21.0 https://github.com/mozilla/geckodriver/releases/tag/v0.21.0
+
## 3.1.3 - 2018-06-14
### Fixed
* You can now set the device serial if you run multiple devices to reverse the traffic when you run Android devices from Ubuntu. Set -e DEVICE_SERIAL=PHONE_ID. If you run this before, the reverse of tcp failed.

```

## Commit 23

Project: vespa-engine/vespa · language: Java · date: 04.02.2022 13:31:11

- MODIFY `controller-server/src/main/java/com/yahoo/vespa/hosted/controller/restapi/filter/AthenzRoleFilter.java` (+2 −2)

```diff
# controller-server/src/main/java/com/yahoo/vespa/hosted/controller/restapi/filter/AthenzRoleFilter.java
@@ -99,9 +99,9 @@ public class AthenzRoleFilter extends JsonSecurityRequestFilterBase {
Optional<ApplicationName> application = Optional.ofNullable(path.get("application")).map(ApplicationName::from);
final Optional<Zone> zone;
- if(path.matches("/application/v4/tenant/{tenant}/application/{application}/{*}/instance/{*}/environment/{environment}/region/{region}/{*}")) {
+ if(path.matches("/application/v4/tenant/{tenant}/application/{application}/instance/{instance}/environment/{environment}/region/{region}/{*}")) {
zone = Optional.of(new Zone(Environment.from(path.get("environment")), RegionNa
```

## Commit 24

Project: protonmail/webclient · language: JavaScript · date: 06.08.2020 11:10:00

- MODIFY `packages/components/containers/overview/PromoteSection.js` (+1 −1)

```diff
# packages/components/containers/overview/PromoteSection.js
@@ -16,7 +16,7 @@ const Panel = ({ model }) => {
<div className="mb2">{model.text}</div>
<div>
{model.action ? (
- <Link className="pm-button pm-button--primary" to={model.link}>
+ <Link className="pm-button inbl pm-button--primary" to={model.link}>
{model.action}
</Link>
) : (

```

## Commit 25

Project: choderalab/openmmtools · language: Python · date: 30.04.2017 10:07:47

- MODIFY `openmmtools/alchemy.py` (+12 −8)
- MODIFY `openmmtools/tests/test_alchemy.py` (+2 −3)

```diff
# openmmtools/alchemy.py
@@ -886,7 +886,7 @@ class AlchemicalFactory(object):
return energy_components
- def replace_reaction_field(self, reference_system, switch_width=1.0*unit.angstroms):
+ def replace_reaction_field(self, reference_system):
"""Replace reaction-field electrostatics with Custom*Force terms to ensure c_rf = 0.
A deep copy of the system is made.
@@ -919,10 +919,13 @@ class AlchemicalFactory(object):
# Create CustomNonbondedForce to handle switched reaction field
epsilon_solvent = reference_force.getReactionFieldDielectric()
r_cutoff = reference_force.getCutoffDistance()
- energy_expression = "ONE_4PI_E
```
```diff
# openmmtools/tests/test_alchemy.py
@@ -511,14 +511,13 @@ def compare_system_forces(reference_system, alchemical_system, positions, name="
# Check that error is small.
def magnitude(vec):
- [nparticles, ndim] = vec.shape
- return np.sqrt(np.sum(vec**2) / float(nparticles))
+ return np.sqrt(np.mean(np.sum(vec**2, axis=1)))
relative_error = magnitude(alchemical_force - reference_force) / magnitude(reference_force)
if np.any(np.abs(relative_error) > MAX_FORCE_RELATIVE_ERROR):
print("========")
err_msg = "Maximum allowable relative force error exceeded (was {:.8f}; allowed {:.8f}).\nalchemical_force = {:.8f}, reference_force = {:.8f
```

## Commit 26

Project: uccser/cs-field-guide · language: JavaScript · date: 11.05.2018 23:29:37

- MODIFY `text/en/chapters/data-representation.md` (+1 −1)

```diff
# text/en/chapters/data-representation.md
@@ -426,7 +426,7 @@ It is really useful to know roughly how many bits you will need to represent a c
{panel type="spoiler" summary="Answers for above challenge"}
1. b (actually, 3 bits is enough as it gives 8 values, but amounts that fit evenly into 8-bit bytes are easier to work with)
2. c (32 bits is slightly too small, so you will need 64 bits)
-3. c (This is a challenging question, but one a database designer would have to think about. There's about 94,000 km of roads in NZ, so if the average length of a road was 1km, there would be too many roads for 16 bits. Either way, 32 bits would be 
```

## Commit 27

Project: opencollective/opencollective-frontend · language: JavaScript · date: 20.04.2020 14:54:45

- MODIFY `lib/errors/index.js` (+7 −1)

```diff
# lib/errors/index.js
@@ -126,8 +126,14 @@ export const getErrorFromGraphqlException = exception => {
return createError();
}
} else {
+ let message = get(firstError, 'message');
+ const sequelizeErrorMessage = get(firstError, 'extensions.exception.errors[0].message');
+ if (sequelizeErrorMessage) {
+ message = `${message}: ${sequelizeErrorMessage}`;
+ }
+
return createError(get(firstError, 'extensions.code'), {
- message: get(firstError, 'message'),
+ message,
payload: firstError?.extensions,
});
}

```

## Commit 28

Project: apple/swift-compiler-rt · language: C · date: 29.04.2019 08:38:43

- MODIFY `lib/builtins/int_lib.h` (+1 −1)

```diff
# lib/builtins/int_lib.h
#if defined(__ELF__) || defined(__MINGW32__) || defined(__wasm__)
#define COMPILER_RT_ALIAS(name, aliasname) \
COMPILER_RT_ABI __typeof(name) aliasname __attribute__((__alias__(#name)));
-#elif defined(__MACH__)
+#elif defined(__APPLE__)
#define COMPILER_RT_ALIAS(name, aliasname) \
__asm__(".globl " SYMBOL_NAME(aliasname)); \
__asm__(SYMBOL_NAME(aliasname) " = " SYMBOL_NAME(name)); \

```

## Commit 29

Project: dotnet/dotnext · language: C# · date: 16.03.2021 22:02:56

- MODIFY `src/cluster/DotNext.Net.Cluster/Net/Cluster/Consensus/Raft/TransportServices/EntriesExchange.cs` (+13 −25)
- ADD `src/cluster/DotNext.Net.Cluster/Net/Cluster/Consensus/Raft/TransportServices/LogEntryMetadata.cs` (+72 −0)
- MODIFY `src/cluster/DotNext.Net.Cluster/Net/Cluster/Consensus/Raft/TransportServices/ServerExchange.Entries.cs` (+7 −10)
- MODIFY `src/cluster/DotNext.Net.Cluster/Net/Cluster/Consensus/Raft/TransportServices/SnapshotExchange.cs` (+3 −8)

```diff
# src/cluster/DotNext.Net.Cluster/Net/Cluster/Consensus/Raft/TransportServices/EntriesExchange.cs
@@ -47,16 +47,11 @@ namespace DotNext.Net.Cluster.Consensus.Raft.TransportServices
return sizeof(int);
}
- internal static int ParseLogEntryPrologue(ReadOnlySpan<byte> input, out long length, out long term, out DateTimeOffset timeStamp, out bool isSnapshot)
+ internal static int ParseLogEntryPrologue(ReadOnlySpan<byte> input, out LogEntryMetadata metadata)
{
var reader = new SpanReader<byte>(input);
-
- length = reader.ReadInt64(true);
- term = reader.ReadInt64(true);
- timeStamp = reader.Read<DateTimeOffset>();
- isSnapshot = ValueTypeExtensions.ToBoolean(reader.Read());
-
- return reader.Con
```
```diff
# src/cluster/DotNext.Net.Cluster/Net/Cluster/Consensus/Raft/TransportServices/LogEntryMetadata.cs
+using System;
+using System.Runtime.InteropServices;
+
+namespace DotNext.Net.Cluster.Consensus.Raft.TransportServices
+{
+ using Buffers;
+
+ [StructLayout(LayoutKind.Auto)]
+ internal readonly struct LogEntryMetadata
+ {
+ internal const int Size = sizeof(long) + sizeof(long) + sizeof(long) + sizeof(byte) + sizeof(int);
+ private const byte NoFlags = 0;
+ private const byte HasIdentifier = 0x01;
+ private const byte IsSnapshotFlag = HasIdentifier << 1;
+
+ private readonly long length, timestamp;
+ private readonly byte flags;
+ private readonly int identifier;
+
+ private LogEntryMetadata(
```
```diff
# src/cluster/DotNext.Net.Cluster/Net/Cluster/Consensus/Raft/TransportServices/ServerExchange.Entries.cs
@@ -18,32 +18,29 @@ namespace DotNext.Net.Cluster.Consensus.Raft.TransportServices
internal readonly struct ReceivedLogEntry : IRaftLogEntry
{
private readonly PipeReader reader;
- private readonly long term, length;
- private readonly DateTimeOffset timestamp;
- private readonly bool isSnapshot;
+ private readonly LogEntryMetadata metadata;
internal ReceivedLogEntry(ref ReadOnlyMemory<byte> prologue, PipeReader reader)
{
- var count = EntriesExchange.ParseLogEntryPrologue(prologue.Span, out length, out term, out timestamp, out isSnapshot);
+ var count = EntriesExchange.ParseLogEntryPrologue(p
```

## Commit 30

Project: swaponline/multicurrencywallet · language: TypeScript · date: 18.12.2018 14:15:32

- MODIFY `shared/pages/History/SwapsHistory/RowHistory/RowHistory.js` (+51 −2)
- MODIFY `shared/pages/Swap/Timer/Timer.js` (+0 −1)
- MODIFY `shared/redux/actions/core.js` (+4 −0)

```diff
# shared/pages/History/SwapsHistory/RowHistory/RowHistory.js
@@ -3,6 +3,7 @@ import PropTypes from 'prop-types'
import moment from 'moment/moment'
import { links } from 'helpers'
+import actions from 'redux/actions'
import { Link } from 'react-router-dom'
import CSSModules from 'react-css-modules'
@@ -23,6 +24,50 @@ export default class RowHistory extends Component {
row: PropTypes.object,
}
+ handleGetFlow = (timeLeft) => {
+ let { row: { id } } = this.props
+
+ if (timeLeft > 0) {
+ return
+ }
+
+ const { flow } = actions.core.getSwapById(id)
+ const { state: {
+ isFinished, isRefunded,
+ refundTransactionHash, refundTxHex,
+ } } = flow
+
+ if (isFini
```
```diff
# shared/pages/Swap/Timer/Timer.js
@@ -30,7 +30,6 @@ export default class Timer extends React.Component {
componentWillMount() {
const { lockTime } = this.state
- console.log(lockTime)
const dateNow = new Date().getTime()
const timeLeft = lockTime - dateNow

```
```diff
# shared/redux/actions/core.js
@@ -2,6 +2,7 @@ import reducers from 'redux/core/reducers'
import actions from 'redux/actions'
import { getState } from 'redux/core'
import SwapApp from 'swap.app'
+import Swap from 'swap.swap'
import { constants } from 'helpers'
@@ -9,6 +10,8 @@ const getOrders = (orders) => {
reducers.core.getOrders({ orders })
}
+const getSwapById = (id) => new Swap(id)
+
const setFilter = (filter) => {
reducers.core.setFilter({ filter })
}
@@ -85,6 +88,7 @@ const markCoinAsVisible = (coin) => {
}
export default {
+ getSwapById,
getOrders,
setFilter,
createOrder,

```
