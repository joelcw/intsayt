// Read by Annotald 2 after parsingInProgress/yidSettings.js (see annotald.toml).

// yidSettings.js says displayCaseMenu = true, but in Annotald 1.x that
// setting did nothing; Annotald 2 would show IcePaHC-style case choices in
// the right-click menu, which do not apply to Yiddish.
displayCaseMenu = false;

// Two keys that yidSettings.js leaves free: n goes to the next problem the
// checks found, m to the next tree a query found (annotald2 --query).
const yidCustomCommands = customCommands;
customCommands = function () {
    yidCustomCommands();
    addCommand({ keycode: 78 }, nextValidationError); // n
    addCommand({ keycode: 77 }, nextQueryMatch); // m
};
