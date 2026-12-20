<script lang="ts">
import { Sprite } from 'pixi-svelte';
import { Button, type ButtonProps } from 'components-pixi';
import { stateModal, stateBet, stateBetDerived } from 'state-shared';

import { UI_BASE_FONT_SIZE, UI_BASE_SIZE } from '../constants';
import { getContext } from '../context';
import { i18nDerived } from '../i18n/i18nDerived';

const props: Partial<Omit<ButtonProps, 'children'>> = $props();
const { stateXstateDerived, eventEmitter } = getContext();
const sizes = { width: UI_BASE_SIZE, height: UI_BASE_SIZE };
const disabled = $derived(!stateXstateDerived.isIdle());
const active = $derived(stateBetDerived.activeBetMode()?.type === 'activate');

const openModal = () => (stateModal.modal = { name: 'buyBonus' });
const disableActiveBetMode = () => (stateBet.activeBetModeKey = 'BASE');
const onpress = () => {
eventEmitter.broadcast({ type: 'soundPressGeneral' });

if (active) {
disableActiveBetMode();
} else {
openModal();
}
};

const getState = (value: {
active: boolean;
disabled: boolean;
hovered: boolean;
pressed: boolean;
}) => {
if (value.disabled) return 'disabled' as const;
if (value.pressed) return 'pressed' as const;
if (value.hovered) return 'hovered' as const;
if (value.active) return 'active' as const;
return 'default' as const;
};
</script>

<Button {...props} {sizes} {disabled} {onpress}>
{#snippet children({ center, hovered, pressed })}
{@const state = getState({
active,
disabled,
hovered,
pressed,
})}

<Sprite
key="rustbolt"
{...center}
anchor={0.5}
width={sizes.width}
height={sizes.height}
alpha={state === 'disabled' ? 0.5 : state === 'pressed' ? 0.8 : 1}
/>

{/snippet}
</Button>
}
}