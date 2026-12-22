<script lang="ts">
import type { Snippet } from 'svelte';

type Props = {
title: Snippet;
description: Snippet;
price: Snippet;
button: Snippet;
image?: string;
};

const props: Props = $props();
</script>

<div class="bonus-card-wrap">
<div class="strip">
{@render props.description()}
</div>

{#if props.image}
<img class="card-image" src={props.image} alt="" />
{/if}

<div class="info">
{@render props.price()}
</div>
{@render props.button()}
</div>

<style lang="scss">
.bonus-card-wrap {
padding: 0.5rem;
flex-direction: column;
display: flex;
justify-content: space-between;

border-radius: 10px;
background: rgba(0, 0, 0, 0.5);
text-align: left;
min-width: 155px;
max-width: 180px;
gap: 0.5rem;
}

.strip {
background: black;
color: white;
border-radius: 6px;
padding: 0.4rem;
font-size: 0.7rem;
line-height: 0.9rem;
text-align: center;
min-height: 2.6rem;
display: flex;
align-items: center;
justify-content: center;
}

.card-image {
width: 100%;
height: auto;
border-radius: 6px;
display: block;
}

.info {
display: flex;
flex-direction: column;
gap: 0.5em;
}
</style>
