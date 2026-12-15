"use strict";

const SAMPLE_URI = "https://example.org:8443/api/v1/student-profile?id=304&group=%D0%9C3%D0%9E-304%D0%91%D0%92-26#results";
const GROUP = "М3О-304БВ-26";
const patterns = {
    fullName: /^\p{L}+(?:[-’']\p{L}+)*(?: \p{L}+(?:[-’']\p{L}+)*){1,2}$/u,
    group: /^М3О-\d{3}БВ-\d{2}$/u,
    phone: /^\+7 \(\d{3}\) \d{3}-\d{2}-\d{2}$/,
    email: /^[^\s@]+@[^\s@]+\.[^\s@]+$/,
    date: /^\d{4}-\d{2}-\d{2}$/,
    uri: /^(https?):\/\/([A-Za-z0-9.-]+)(?::([0-9]{1,5}))?(\/[^?#\s]*)?(?:\?([^#\s]*))?(?:#([^\s]*))?$/u
};

function exactMatch(pattern, value) {
    const match = pattern.exec(value);
    // JS $ can match before a final line break. Require the WHOLE match explicitly.
    return match !== null && match[0] === value;
}

function isRealDate(value) {
    if (!exactMatch(patterns.date, value)) return false;
    const [year, month, day] = value.split("-").map(Number);
    if (year < 1 || month < 1 || month > 12 || day < 1 || day > 31) return false;
    const parsed = new Date(0);
    parsed.setUTCFullYear(year, month - 1, day);
    parsed.setUTCHours(0, 0, 0, 0);
    return parsed.getUTCFullYear() === year && parsed.getUTCMonth() === month - 1 && parsed.getUTCDate() === day;
}

function isHttpUri(value) {
    if (!value || /\s/u.test(value)) return false;
    try {
        const url = new URL(value);
        return (url.protocol === "http:" || url.protocol === "https:") && url.hostname !== "";
    } catch {
        return false;
    }
}

function parseWithRegex(value) {
    const m = patterns.uri.exec(value);
    if (!m || m[0] !== value) return null;
    return {protocol: m[1] + ":", hostname: m[2], port: m[3] || "",
        pathname: m[4] || "/", search: m[5] === undefined ? "" : "?" + m[5],
        hash: m[6] === undefined ? "" : "#" + m[6]};
}

function parseWithURL(value) {
    const url = new URL(value);
    return {protocol: url.protocol, hostname: url.hostname, port: url.port,
        pathname: url.pathname, search: url.search, hash: url.hash};
}

function validate(values) {
    const errors = {};
    if (!exactMatch(patterns.fullName, values.fullName || "")) errors.fullName = "Введите 2–3 части имени через один пробел.";
    if (!exactMatch(patterns.group, values.group || "")) errors.group = "Нужен формат М3О-304БВ-26 с кириллическими М/О/Б/В.";
    if (!exactMatch(patterns.phone, values.phone || "")) errors.phone = "Нужен формат +7 (999) 123-45-67.";
    if (!exactMatch(patterns.email, values.email || "")) errors.email = "Проверьте адрес: имя@домен.зона без пробелов.";
    if (!isRealDate(values.date || "")) errors.date = "Введите существующую дату YYYY-MM-DD, год 0001–9999.";
    if (!isHttpUri(values.uri || "")) errors.uri = "Введите абсолютный HTTP(S)-адрес без пробелов.";
    return errors;
}

const LabValidation = {patterns, exactMatch, isRealDate, isHttpUri, parseWithRegex, parseWithURL, validate, SAMPLE_URI, GROUP};
if (typeof module !== "undefined" && module.exports) module.exports = LabValidation;
if (typeof window !== "undefined") window.LabValidation = LabValidation;

if (typeof document !== "undefined") {
    document.addEventListener("DOMContentLoaded", () => {
        const form = document.querySelector("#student-form");
        const result = document.querySelector("#result");
        const uriResult = document.querySelector("#uri-result");
        const encoded = encodeURIComponent(GROUP);
        document.querySelector("#encoded-group").textContent = encoded;
        document.querySelector("#decoded-group").textContent = decodeURIComponent(encoded);

        function showURI(value) {
            uriResult.textContent = "";
            if (!isHttpUri(value)) return;
            const parsed = parseWithURL(value);
            const regex = parseWithRegex(value);
            const table = document.createElement("table");
            for (const [key, val] of Object.entries(parsed)) {
                const row = table.insertRow();
                row.insertCell().textContent = key;
                row.insertCell().textContent = val || "—";
            }
            uriResult.append(table);
            const query = document.createElement("p");
            query.textContent = "Параметры запроса: " + JSON.stringify([...new URL(value).searchParams]);
            uriResult.append(query);
            const comparison = document.createElement("p");
            comparison.textContent = regex ? "Учебная регулярка также распознала компоненты." : "URL-парсер распознал адрес; учебная регулярка этот вариант не поддерживает.";
            uriResult.append(comparison);
        }

        form.addEventListener("submit", event => {
            event.preventDefault();
            const values = Object.fromEntries(new FormData(form));
            const errors = validate(values);
            for (const name of ["fullName", "group", "phone", "email", "date", "uri"]) {
                const field = form.elements.namedItem(name);
                field.setAttribute("aria-invalid", String(Boolean(errors[name])));
                document.querySelector("#error-" + name).textContent = errors[name] || "";
            }
            const valid = Object.keys(errors).length === 0;
            result.textContent = valid ? "Все поля прошли учебную проверку. Данные никуда не отправлены." : "Исправьте отмеченные поля.";
            result.dataset.state = valid ? "valid" : "invalid";
            showURI(values.uri);
        });
        document.querySelector("#fill-example").addEventListener("click", () => {
            const values = {fullName: "Коржов Даниил Кириллович", group: GROUP,
                phone: "+7 (999) 123-45-67", email: "student10@example.org", date: "2026-12-15", uri: SAMPLE_URI};
            for (const [key, value] of Object.entries(values)) form.elements.namedItem(key).value = value;
        });
        showURI(SAMPLE_URI);
    });
}
