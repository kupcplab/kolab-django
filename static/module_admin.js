// 블록 종류에 필요한 입력칸만 보여주고, 입력 방법을 안내함
document.addEventListener('DOMContentLoaded', function () {
    const SHOW = {
        text: ['text'], chips: ['text'], images: ['image1', 'image2'],
        cards: ['text', 'note'], table: ['text', 'note'], free: ['rich']
    };
    const HINT = {
        text: '글을 그대로 적어주세요.',
        chips: '쉼표(,)로 구분해서 적어주세요. 예: 기쁨, 희망, 사랑',
        cards: '한 줄에 카드 하나: 대상 | 프로그램 | 회기·시간',
        table: '첫 줄은 열 이름, 다음 줄부터 한 줄에 한 행. 칸은 | 로 구분합니다.'
    };
    function update(select) {
        const block = select.closest('.inline-related');
        if (!block) return;
        ['text', 'image1', 'image2', 'rich', 'note'].forEach(function (name) {
            const row = block.querySelector('.field-' + name);
            if (row) row.style.display = SHOW[select.value].includes(name) ? '' : 'none';
        });
        const row = block.querySelector('.field-text');
        let help = row.querySelector('.block-hint');
        if (!help) {
            help = document.createElement('div');
            help.className = 'help block-hint';
            row.appendChild(help);
        }
        help.textContent = HINT[select.value] || '';
    }
    const SELECTOR = 'select[name$="-kind"]';
    document.querySelectorAll(SELECTOR).forEach(update);
    document.addEventListener('change', function (e) {
        if (e.target.matches(SELECTOR)) update(e.target);
    });
    document.addEventListener('formset:added', function (e) {
        e.target.querySelectorAll(SELECTOR).forEach(update);
    });

    // ----- 블록 순서 바꾸기(▲▼)와 복사 -----
    // 입력칸 번호가 섞이지 않도록 HTML은 옮기지 않고, 화면에 보이는 순서만 바꿈
    const BLOCK = '.inline-related[id^="blocks-"]:not(.empty-form)';
    const field = (block, name) => block.querySelector('[name="' + block.id + '-' + name + '"]');
    const position = block => Number(field(block, 'order').value) || 0;
    const sorted = () => Array.from(document.querySelectorAll(BLOCK))
        .map((block, index) => ({ block, index }))
        .sort((a, b) => position(a.block) - position(b.block) || a.index - b.index)
        .map(item => item.block);

    function arrange() {
        const blocks = sorted();
        if (!blocks.length) return;
        const parent = blocks[0].parentElement;
        parent.style.display = 'flex';
        parent.style.flexDirection = 'column';
        Array.from(parent.children).forEach(function (child, i) {
            // 제목은 맨 위, "블록 더 추가하기"는 맨 아래
            child.style.order = i === 0 ? -1 : 1000;
        });
        blocks.forEach((block, i) => { block.style.order = i; });
    }

    function renumber(blocks) {
        blocks.forEach((block, i) => { field(block, 'order').value = (i + 1) * 10; });
        arrange();
    }

    function move(block, step) {
        const blocks = sorted();
        const from = blocks.indexOf(block);
        const to = from + step;
        if (to < 0 || to >= blocks.length) return;
        [blocks[from], blocks[to]] = [blocks[to], blocks[from]];
        renumber(blocks);
        block.scrollIntoView({ block: 'center' });
    }

    function copy(source) {
        const group = source.closest('.inline-group');
        group.querySelector('.add-row a, .add-row button').click();
        const all = document.querySelectorAll(BLOCK);
        const target = all[all.length - 1];
        ['kind', 'subtitle', 'text', 'note', 'rich'].forEach(function (name) {
            field(target, name).value = field(source, name).value;
        });
        const sourceId = field(source, 'id').value;
        field(target, 'copy_from').value = sourceId || field(source, 'copy_from').value;
        update(field(target, 'kind'));
        // 자유 편집기는 조금 늦게 만들어지므로 기다렸다가 내용을 넣음
        const from = window.editors && window.editors[field(source, 'rich').id];
        if (from) {
            const data = from.getData();
            let tries = 0;
            const timer = setInterval(function () {
                const to = window.editors[field(target, 'rich').id];
                if (to) to.setData(data);
                if (to || ++tries > 50) clearInterval(timer);
            }, 100);
        }
        const blocks = sorted().filter(block => block !== target);
        blocks.splice(blocks.indexOf(source) + 1, 0, target);
        renumber(blocks);
        target.scrollIntoView({ block: 'center' });
    }

    function addButtons(block) {
        const heading = block.querySelector('h3');
        if (!heading || heading.querySelector('.block-tools')) return;
        const tools = document.createElement('span');
        tools.className = 'block-tools';
        tools.style.marginLeft = '16px';
        [['▲ 위로', () => move(block, -1)], ['▼ 아래로', () => move(block, 1)], ['복사', () => copy(block)]]
            .forEach(function ([label, action]) {
                const button = document.createElement('button');
                button.type = 'button';
                button.className = 'button';
                button.textContent = label;
                button.style.marginRight = '6px';
                button.style.padding = '3px 10px';
                button.addEventListener('click', action);
                tools.appendChild(button);
            });
        heading.appendChild(tools);
    }

    document.querySelectorAll(BLOCK).forEach(addButtons);
    arrange();
    document.addEventListener('change', function (e) {
        if (e.target.matches('input[name^="blocks-"][name$="-order"]')) arrange();
    });
    document.addEventListener('formset:added', function (e) {
        // 새 블록은 맨 아래에 놓음
        const others = Array.from(document.querySelectorAll(BLOCK)).filter(block => block !== e.target);
        field(e.target, 'order').value = Math.max(0, ...others.map(position)) + 10;
        addButtons(e.target);
        arrange();
    });
    document.addEventListener('formset:removed', arrange);
});
