<script lang="ts">
import { Graphics, Container } from 'pixi-svelte';
import { Button, type ButtonProps } from 'components-pixi';
import { stateBet, stateBetDerived, stateConfig } from 'state-shared';

import { UI_BASE_SIZE } from '../constants';
import { getContext } from '../context';

const props: Partial<Omit<ButtonProps, 'children'>> = $props();
const context = getContext();
const sizes = { width: UI_BASE_SIZE, height: UI_BASE_SIZE };
const biggest = $derived(stateConfig.betAmountOptions[stateConfig.betAmountOptions.length - 1]);
const disabled = $derived(!context.stateXstateDerived.isIdle() || stateBet.betAmount === biggest);

const onpress = () => {
	context.eventEmitter.broadcast({ type: 'soundPressGeneral' });

	const nextBigger = [...stateConfig.betAmountOptions]
	.sort((a, b) => a - b)
	.find((option) => option > stateBet.betAmount);

	stateBetDerived.setBetAmount(nextBigger || biggest);
};
</script>
<Button {...props} {sizes} {onpress} {disabled}>
{#snippet children({ center, hovered })}
<Container {...center}>
<Graphics draw={(g) => { const col = disabled ? 0x666666 : 0xffffff; g.clear(); g.circle(0, 0, 40).fill({ color: 0x0b0618, alpha: 0.95 }); g.circle(0, 0, 40).stroke({ width: 4, color: hovered ? 0xfff0a0 : 0xf5c542 }); g.rect(-18, -4, 36, 8).fill({ color: col }); g.rect(-4, -18, 8, 36).fill({ color: col }); }} />
</Container>
{/snippet}
</Button>
