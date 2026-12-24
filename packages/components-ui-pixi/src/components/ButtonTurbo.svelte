<script lang="ts">
import { Graphics, Container } from 'pixi-svelte';
import { Button, type ButtonProps } from 'components-pixi';
import { stateBet, stateBetDerived } from 'state-shared';

import { UI_BASE_SIZE } from '../constants';
import { getContext } from '../context';

const props: Partial<Omit<ButtonProps, 'children'>> = $props();
const context = getContext();
const sizes = { width: UI_BASE_SIZE, height: UI_BASE_SIZE };
const active = $derived(stateBet.isTurbo);
const disabled = $derived(stateBet.isSpaceHold);

const onpress = () => {
context.eventEmitter.broadcast({ type: 'soundPressGeneral' });
stateBetDerived.updateIsTurbo(!stateBet.isTurbo, { persistent: true });
};

context.eventEmitter.subscribeOnMount({
stopButtonClick: () => stateBetDerived.updateIsTurbo(true, { persistent: false }),
stopButtonEnable: () => stateBetDerived.updateIsTurbo(false, { persistent: false }),
});
</script>

<Button {...props} {sizes} {onpress} {disabled}>
{#snippet children({ center, hovered })}
<Container {...center}>
<Graphics
draw={(g) => {
const bolt = active ? 0xff8800 : 0x888888;
g.clear();
g.circle(0, 0, 40).fill({ color: 0x0b0618, alpha: 0.95 });
g.circle(0, 0, 40).stroke({ width: 4, color: hovered ? 0xfff0a0 : 0xf5c542 });
g.poly([6, -28, -14, 4, -2, 4, -8, 28, 14, -6, 2, -6]).fill({ color: bolt });
}}
/>
</Container>
{/snippet}
</Button>
}
}