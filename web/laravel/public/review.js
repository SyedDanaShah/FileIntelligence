'use strict';
const el = id => document.getElementById(id);
const folders = el('folders');
const marked = new Set();
const protectedRoots = new Set();
const roots = () => Array.from(folders.options, o => o.value);
const statusText = text => el('status').textContent = text;
let result = null;

function reset() {
    result = null;
    marked.clear();
    statusText('Scan all listed folders to compare files.');
    render();
}

function preferred(group) {
    const safe = group.find(f => protectedRoots.has(f.root));
    if (safe) return safe;
    if (el('priority').value === 'Oldest modified') return group.at(-1);
    if (el('priority').value === 'Prefer selected folder') {
        return group.find(f => f.root === folders.value) || group[0];
    }
    return group[0];
}

function render(select = false) {
    const rows = el('rows');
    rows.replaceChildren();
    const groups = result?.groups || [];
    const count = groups.reduce((sum, group) => sum + group.length, 0);
    el('counts').textContent = groups.length + (groups.length === 1 ? " group · " : " groups · ") + count + ' files';
    let bytes = 0;
    let potential = 0;
    el('protect').textContent = protectedRoots.has(folders.value) ? 'Unprotect folder' : 'Protect folder';
    el('scan').disabled = !folders.length;
    for (const [index, group] of (result?.groups || []).entries()) {
        const keeper = preferred(group);
        for (const file of group) {
            const safe = protectedRoots.has(file.root);
            const recommended = !safe && file !== keeper;
            if (recommended) potential += file.size;
            if (select && recommended) marked.add(file.id);
            const checked = marked.has(file.id);
            if (checked) bytes += file.size;
            const filter = el('mode').value;
            if ((filter === 'Protected' && !safe) || (filter === 'Marked' && !checked)
                || (filter === 'Recommended' && !recommended)
                || !file.path.toLowerCase().includes(el('query').value.toLowerCase())) continue;

            const row = rows.insertRow();
            row.className = checked ? 'marked' : recommended ? '' : 'keep';
            const box = document.createElement('input');
            box.type = 'checkbox';
            box.setAttribute('aria-label', 'Mark ' + file.path);
            box.checked = checked;
            box.disabled = safe || (!checked && group.filter(f => !marked.has(f.id)).length === 1);
            box.onchange = () => {
                if (box.checked) marked.add(file.id);
                else marked.delete(file.id);
                render();
            };
            row.insertCell().append(box);
            const label = safe ? 'Protected' : recommended ? 'Review' : 'Keep';
            for (const text of [index + 1, label, new Date(file.time * 1000).toLocaleString(),
                file.size.toLocaleString() + ' B', file.path]) row.insertCell().textContent = text;
            row.lastChild.title = 'File ID: ' + file.id;
        }
    }
    el('empty').hidden = !!rows.children.length;
    el('empty').textContent = !result ? 'Run a scan to compare your folders.'
        : result.groups.length ? 'No rows match the filter.' : 'No comparable duplicates found.';
    el('total').textContent = 'Potential: ' + potential.toLocaleString() + ' B · Marked: ' +
        marked.size + ' files · ' + bytes.toLocaleString() + ' B';
    el('review').disabled = !marked.size;
}

el('add').onclick = () => el('picker').showModal();
el('cancel').onclick = () => el('picker').close();
el('pick').onsubmit = event => {
    event.preventDefault();
    const field = el('folder');
    const input = field.value.trim();
    const match = input.match(/^https:\/\/drive\.google\.com\/drive\/(?:u\/\d+\/)?folders\/([\w-]+)(?:[?#].*)?$/);
    const id = match ? match[1] : input;
    if (!/^[\w-]{1,200}$/.test(id) || roots().includes(id) || folders.length >= 8) {
        field.setCustomValidity('Enter a different folder ID or link. Limit of eight folders.');
        field.reportValidity();
        return;
    }
    folders.add(new Option(id, id, false, true));
    el('picker').close();
    reset();
};
el('folder').oninput = event => event.target.setCustomValidity('');
el('picker').onclose = () => {
    el('folder').setCustomValidity('');
    el('pick').reset();
};
el('remove').onclick = () => {
    if (folders.selectedIndex < 0) return;
    protectedRoots.delete(folders.value);
    folders.remove(folders.selectedIndex);
    if (folders.length) folders.selectedIndex = 0;
    reset();
};
el('protect').onclick = () => {
    const id = folders.value;
    if (!id) return statusText('Highlight a folder first.');
    if (protectedRoots.has(id)) protectedRoots.delete(id);
    else protectedRoots.add(id);
    folders.selectedOptions[0].textContent = (protectedRoots.has(id) ? '[Protected] ' : '') + id;
    marked.clear();
    render();
};
el('clear').onclick = () => { marked.clear(); render(); };
el('recommend').onclick = () => { marked.clear(); render(true); };
el('priority').onchange = el('clear').onclick;
folders.onchange = () => {
    if (el('priority').value === 'Prefer selected folder') marked.clear();
    render();
};
el('query').oninput = el('mode').onchange = () => render();
el('review').onclick = () => {
    el('paths').replaceChildren();
    for (const file of result.groups.flat()) {
        if (!marked.has(file.id)) continue;
        const line = document.createElement('li');
        line.textContent = file.path + ' (' + file.id + ')';
        el('paths').append(line);
    }
    el('dialog').showModal();
};
el('scan').onclick = async () => {
    reset();
    const controls = ['add', 'remove', 'scan'];
    controls.forEach(id => el(id).disabled = true);
    statusText('Comparing file metadata…');
    try {
        const response = await fetch('/scan', {
            method: 'POST',
            headers: {'Content-Type': 'application/json', 'Accept': 'application/json',
                'X-CSRF-TOKEN': document.querySelector('meta[name="csrf-token"]').content},
            body: JSON.stringify({roots: roots(), source: document.querySelector('main').dataset.source})
        });
        if (!response.ok) {
            statusText([401,419].includes(response.status) ? 'Session expired. Reload and reconnect.'
                : 'Scan incomplete. Check access or try smaller folders.');
            return;
        }
        result = await response.json();
        statusText(result.count + ' files scanned · ' +
            result.skipped + ' skipped');
    } catch {
        statusText('Scan interrupted. Check your connection and retry.');
    } finally {
        controls.forEach(id => el(id).disabled = false);
        render();
    }
};
render();
