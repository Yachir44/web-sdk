<script lang="ts">
import { Sprite, type SpriteProps } from 'pixi-svelte';

import { getSymbolInfo } from '../game/utils';
import { SYMBOL_SIZE } from '../game/constants';
import { getContext } from '../game/context';
import { onMount } from 'svelte';

type Props = {
x?: number;
y?: number;
state?: string;
symbolInfo: ReturnType<typeof getSymbolInfo>;
oncomplete?: () => void;
};

const props: Props = $props();
const context = getContext();

let pulse = $state(1);

onMount(() => {

let time = 0;
const ticker = context.stateApp.pixiApplication?.ticker;
const tick = () => {
if (props.state === 'win') {
time += 0.12;
pulse = 1 + Math.sin(time) * 0.06;
} else {
time = 0;
pulse = 1;
}
};
ticker?.add(tick);
return () => ticker?.remove(tick);
});

$effect(() => {
props.symbolInfo;
if (props.state === 'win') { setTimeout(() => props.oncomplete?.(), 700); } else { props.oncomplete?.(); }
});
</script>

<Sprite
x={props.x}
y={props.y}
anchor={0.5}
key={props.symbolInfo.assetKey}
width={SYMBOL_SIZE * props.symbolInfo.sizeRatios.width * pulse}
height={SYMBOL_SIZE * props.symbolInfo.sizeRatios.height * pulse}
/>
}