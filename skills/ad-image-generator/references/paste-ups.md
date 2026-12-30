# Paste-ups

A paste-up is the picked draft rearranged into the framing the type plan needs, with its seams showing. The final copies its sizes and places closely, so the size you set here is the size you get.

**Build it** as an HTML page at the final's shape, and export it with `scripts/render_layout.py`:

- The draft fills the page. Each object to enlarge or move is another copy of the draft, enlarged, trimmed to the object's outline with `clip-path`, and scaled from where the object touches the scene, such as its base on a counter. Things that stand together grow by the same amount.
- Where an original still shows beside its copy, lay a patch of the draft's own background over it.
- To move the whole scene, or a strip of it such as a counter's front edge, shift that piece and fill the gap by stretching the plain surface beside it. A flat band close to that surface's color can come back in the final as a band. Where the scene itself has to go on, leave the gap flat and name what goes there.
- Measure each object as a share of the frame, adjust with the words laid over it until the ad works, and export it without them.

**Open the final's prompt** with what the picture is, then say what stays and what fills the seams:

> Reference 1 is a rough paste-up: enlarged cutouts of three bottles laid over a photograph of a kitchen. Turn it into one real, seamless photograph. Keep every bottle at exactly the size and in exactly the place it has in the paste-up. Where a cutout's edge shows, continue the wall and the wooden counter behind it. The counter holds three bottles only, each with its own soft contact shadow, lit from the window at the left.

Name what continues into each gap, and count the objects, so leftover originals go. Then ask for the finish and the real label. The final can also repeat a fault on the pasted product, such as a wrong count on the label or a gap under the cap, so correct it in the paste-up or compare that spot with the package photo afterward.

**When the tool takes no local file,** edit the pick inside the tool: name the one change, such as "each bottle becomes half again as tall", and say that everything else stays exactly as it is. An edit moves about half as far as asked, so measure the result and edit it again until it holds the size. That edit becomes the pick.
