<script lang="ts">
	import { Container, Graphics } from 'pixi-svelte';
		import { Button, type ButtonProps } from 'components-pixi';
			import { OnHotkey } from 'components-shared';
				import { stateBetDerived } from 'state-shared';

					import ButtonBetProvider from './ButtonBetProvider.svelte';
						import { UI_BASE_SIZE } from '../constants';

							const props: Partial<Omit<ButtonProps, 'children'>> = $props();
								const disabled = $derived(!stateBetDerived.isBetCostAvailable());
									const sizes = { width: UI_BASE_SIZE, height: UI_BASE_SIZE };
									</script>

									<ButtonBetProvider>
										{#snippet children({ key, onpress })}
												<OnHotkey hotkey="Space" {disabled} {onpress} />
														<Button {...props} {sizes} {onpress} {disabled}>
																	{#snippet children({ center, hovered })}
																					<Container {...center}>
																										<Graphics
																																draw={(g) => {
																																								const gold = disabled || ['spin_disabled', 'stop_disabled'].includes(key) ? 0x888888 : 0xf5c542;
																																															g.circle(0, 0, 80).fill({ color: 0x0b0618, alpha: 0.95 });
																																																						g.circle(0, 0, 80).stroke({ width: 5, color: hovered ? 0xfff0a0 : gold });
g.arc(0, 0, 40, -0.9, 4.38).stroke({ width: 8, color: gold });
g.poly([9.7, -45.4, -6.9, -20.1, -18.9, -55.4]).fill({ color: gold });
																																}}
																																					/>
																																									</Container>
																																												{/snippet}
																																														</Button>
																																															{/snippet}
																																															</ButtonBetProvider>
																																}}