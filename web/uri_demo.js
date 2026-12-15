"use strict";
const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert/strict");
const lab = require("./validation.js");
const regex = lab.parseWithRegex(lab.SAMPLE_URI);
const url = lab.parseWithURL(lab.SAMPLE_URI);
assert.deepEqual(regex, url);
const encoded = encodeURIComponent(lab.GROUP);
const decoded = decodeURIComponent(encoded);
assert.equal(decoded, lab.GROUP);
const query = Object.fromEntries(new URL(lab.SAMPLE_URI).searchParams);
assert.equal(query.group, lab.GROUP);
const ipv6 = "https://[::1]:8443/path";
assert.equal(lab.parseWithRegex(ipv6), null);
assert.equal(lab.parseWithURL(ipv6).hostname, "[::1]");
const report = {sample: lab.SAMPLE_URI, regex, url, query,
    percent: {original: lab.GROUP, encoded, decoded},
    limits: {ipv6, regex: lab.parseWithRegex(ipv6), url: lab.parseWithURL(ipv6)},
    naming: [
        ["LK_employee", "employeeAccount", "camelCase; английский термин без русской аббревиатуры"],
        ["user_kabinet", "userAccount", "единый английский язык и camelCase"],
        ["Student_name", "studentName", "camelCase для переменной"],
        ["lichnyKabinetEmployee", "employeeAccount", "понятный английский термин вместо транслита"],
        ["/api/LK_employee/get-Dannye?user_Nomer=304", "/api/employee-accounts?userId=304", "kebab-case для ресурса, camelCase для параметров"]
    ],
    originalNamingURI: "https://server.example/LK_employee/get-Dannye?user_Nomer=304",
    normalizedURI: "https://server.example/employee-accounts?userId=304"};
console.log(JSON.stringify(report, null, 2));
fs.mkdirSync(path.join(__dirname, "../evidence"), {recursive: true});
fs.writeFileSync(path.join(__dirname, "../evidence/uri.json"), JSON.stringify(report, null, 2) + "\n");
