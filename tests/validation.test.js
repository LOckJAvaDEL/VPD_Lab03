"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const v = require("../web/validation.js");
const cases = [];
function check(name, actual, expected) {
    assert.deepEqual(actual, expected, name);
    cases.push({name, passed: true});
}
check("Cyrillic group accepted", v.exactMatch(v.patterns.group, v.GROUP), true);
for (const s of ["M3O-304БВ-26", "М3O-304БВ-26", "М3О-30БВ-26", "М3О-304БВ-26\n", "М3О-٣٠٤БВ-26"]) {
    check("Invalid group " + JSON.stringify(s), v.exactMatch(v.patterns.group, s), false);
}
check("Phone accepted", v.exactMatch(v.patterns.phone, "+7 (999) 123-45-67"), true);
for (const s of ["89991234567", "+7(999)123-45-67", "+7 (999) 123-45-67\n"]) {
    check("Invalid phone " + JSON.stringify(s), v.exactMatch(v.patterns.phone, s), false);
}
check("Email accepted", v.exactMatch(v.patterns.email, "student10@example.org"), true);
for (const s of ["a@@example.org", "a b@example.org", "a@example", "a@example.org\n"]) {
    check("Invalid email " + JSON.stringify(s), v.exactMatch(v.patterns.email, s), false);
}
for (const s of ["2024-02-29", "2000-02-29", "2026-12-15", "0001-01-01", "0099-12-31"]) {
    check("Real date " + s, v.isRealDate(s), true);
}
for (const s of ["2026-02-31", "2026-02-29", "1900-02-29", "2026-04-31", "2026-13-01", "2026-00-10", "2026-01-00", "2026-1-01", "0000-01-01", "2026-01-01\n"]) {
    check("Impossible or malformed date " + JSON.stringify(s), v.isRealDate(s), false);
}
check("Regex alone admits impossible date", v.exactMatch(v.patterns.date, "2026-02-31"), true);
for (const s of [v.SAMPLE_URI, "http://example.org", "https://[::1]:8443/path", "https://example.org/путь"]) {
    check("HTTP URI " + s, v.isHttpUri(s), true);
}
for (const s of ["example.org", "javascript:alert(1)", "mailto:a@example.org", "https://example.org:70000", "https://example.org/a b", "https://", ""]) {
    check("Invalid or out-of-scope URI " + JSON.stringify(s), v.isHttpUri(s), false);
}
check("URI parser agreement for sample", v.parseWithRegex(v.SAMPLE_URI), v.parseWithURL(v.SAMPLE_URI));
check("Regex is narrower than URL for IPv6", v.parseWithRegex("https://[::1]/"), null);
check("Group percent-encoding roundtrip", decodeURIComponent(encodeURIComponent(v.GROUP)), v.GROUP);
check("Query decoding", new URL(v.SAMPLE_URI).searchParams.get("group"), v.GROUP);
const good = {fullName: "Коржов Даниил Кириллович", group: v.GROUP,
    phone: "+7 (999) 123-45-67", email: "student10@example.org", date: "2026-12-15", uri: v.SAMPLE_URI};
check("Whole valid form", v.validate(good), {});
check("Empty form marks six fields", Object.keys(v.validate({})).length, 6);
check("HTML-looking name rejected", Boolean(v.validate({...good, fullName: "<img src=x onerror=alert(1)>"}).fullName), true);
const out = path.join(__dirname, "../evidence");
fs.mkdirSync(out, {recursive: true});
fs.writeFileSync(path.join(out, "validation-tests.json"), JSON.stringify({passed: cases.length, cases}, null, 2) + "\n");
console.log("PASS:", cases.length, "validation cases");
