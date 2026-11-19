# The junior brief: a tour

A junior is learning. They don't yet know what things are called or how the pieces fit, so the brief goes bottom-up: from something concrete they can open and run, outward to the whole.

After the three shared sections, in this order:

- **The tour.** The main flow as numbered stops, with one diagram of the stops. Each stop says what happens, links where it lives in the code, says what to look for when they open the file, and carries a **refresher** box for any concept beyond their baseline.
- **Where the data lives.** What is stored where, as a small table.
- **Code map.** The folders and modules, one line each. Define the module vocabulary the code uses (module, interface, seam, adapter) the first time it appears.
- **Where to make a change.** A table: to change X, start at this file, test at this file.
- **Rules not to break.** Each invariant in plain words, with the reason it exists.
- **Your first change.**
  - The setup commands.
  - A safe exercise: break one rule on purpose and watch a test catch it. Run it on the snapshot first, and describe the failure you saw.
  - How to pick and test a first ticket.
  - What to ask about before touching it.
  - The first week, day by day.
- **Who to ask and where things live.** From step 2's answers.
- A link to the senior brief, when one exists.

Place each refresher at the stop that first needs it.
